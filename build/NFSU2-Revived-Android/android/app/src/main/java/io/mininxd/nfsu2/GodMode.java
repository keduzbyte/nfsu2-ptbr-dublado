package io.mininxd.nfsu2;

import android.content.Context;
import android.content.SharedPreferences;
import android.util.Log;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.Map;

/**
 * "Modo Deus" (God Mode): preset de desempenho maximo do NFSU2 PT-BR.
 *
 * Atua em todas as frentes que o runtime pre-compilado permite controlar sem
 * recompilar o core nativo:
 *  - resolucao interna em 60% (1440x648 na tela 2400x1080) e limite de 60 FPS;
 *  - registro grafico do jogo (android_registry.dat) no LOD minimo, sem crowd,
 *    reflexos, particulas, motion blur, light streaks, glow, DOF, chuva, etc.;
 *  - DXVK com mais threads de compilacao de pipeline (dxvk.conf) para evitar
 *    engasgos quando materiais novos aparecem em alta velocidade;
 *  - clock sustainer / boost de CPU e GPU ativo tambem durante o gameplay
 *    (GpuClockGovernor.setGameplayActive(true));
 *  - supressao de crowd no engine Rust e limite de carros de roam reduzido.
 */
final class GodMode {
    static final String PRESET_ID = "god";
    private static final String TAG = "NFSU2-GodMode";

    private GodMode() {}

    static boolean isEnabled(Context context) {
        if (context == null) return false;
        try {
            SharedPreferences sp = GameOptions.prefs(context);
            return PRESET_ID.equalsIgnoreCase(sp.getString("active_preset", ""));
        } catch (Throwable ignored) {
            return false;
        }
    }

    static final String RESOLUTION_PERCENT = "60";

    /** Tamanho de renderizacao do Modo Deus: 60% da tela, com os mesmos limites do GameOptions. */
    static int[] renderSize(int width, int height) {
        float scale = 0.60f;
        int dispW = Math.max(320, width);
        int dispH = Math.max(240, height);
        int w = Math.round(dispW * scale / 2f) * 2;
        int h = Math.round(dispH * scale / 2f) * 2;
        if (h < 240) { h = 240; w = Math.round((h * (float) dispW / dispH) / 2f) * 2; }
        if (w < 320) { w = 320; h = Math.round((w * (float) dispH / dispW) / 2f) * 2; }
        w = Math.min(8192, Math.max(320, w & ~1));
        h = Math.min(8192, Math.max(240, h & ~1));
        return new int[] {w, h};
    }

    /** Perfil de registro grafico do jogo: maximo FPS mantendo o visual noturno. */
    private static final String[][] REGISTRY_VALUES = {
            {"g_animatedtextureenable", "0"},
            {"g_bleachbypassenable", "0"},
            {"g_cardamageenable", "0"},
            {"g_carenvironmentmapenable", "0"},
            {"g_carenvironmentmapupdatedata", "0"},
            {"g_carheadlightenable", "0"},
            {"g_carlightingenable", "0"},
            {"g_carlodlevel", "0"},
            {"g_carshadowenable", "0"},
            {"g_crowdenable", "0"},
            {"g_depthoffieldenable", "0"},
            {"g_fogenable", "0"},
            {"g_horizonfogenable", "0"},
            {"g_lightglowenable", "0"},
            {"g_lightstreaksenable", "0"},
            {"g_motionblurenable", "0"},
            {"g_overbrightenable", "0"},
            {"g_particlesystemenable", "0"},
            {"g_performancelevel", "0"},
            {"g_rainenable", "0"},
            {"g_roadreflectionenable", "0"},
            {"g_texturefiltering", "1"},
            {"g_tintingenable", "0"},
            {"g_vsyncon", "0"},
            {"g_worldlodlevel", "0"},
    };

    /** Chamado no GameActivity.onCreate antes do boot do guest. */
    static void prepareBeforeBoot(Context context, String gameRootPath) {
        try {
            android.system.Os.setenv("NFSU2_CROWD", "0", true);
        } catch (Throwable ignored) {}
        try {
            android.system.Os.setenv("NFSU2_ROAM_MAX_CARS", "1", true);
        } catch (Throwable ignored) {}
        try {
            if (gameRootPath != null && !gameRootPath.isEmpty()) {
                applyRegistry(new File(gameRootPath));
            }
        } catch (Throwable t) {
            Log.w(TAG, "applyRegistry: " + t.getMessage());
        }
    }

    /** Chamado depois do GamePerformanceBooster gerar o dxvk.conf. */
    static void applyAfterBooster(Context context, String gameRootPath) {
        try {
            if (gameRootPath != null && !gameRootPath.isEmpty()) {
                tuneDxvkConf(new File(gameRootPath));
            }
        } catch (Throwable t) {
            Log.w(TAG, "tuneDxvkConf: " + t.getMessage());
        }
        try {
            GpuClockGovernor.setGameplayActive(true);
            GpuClockGovernor.lockPeakClocks(true);
        } catch (Throwable t) {
            Log.w(TAG, "gpu boost: " + t.getMessage());
        }
        startWatchdog();
        Log.i(TAG, "Modo Deus ativo (60% resolucao, LOD minimo, boost de CPU/GPU, DXVK tunado)");
    }

    private static final java.util.concurrent.atomic.AtomicBoolean sWatchdogStarted =
            new java.util.concurrent.atomic.AtomicBoolean(false);

    /** Reafirma o lock de clocks maximos a cada 300 ms (mais agressivo que o watchdog padrao de 1 s). */
    private static void startWatchdog() {
        if (!sWatchdogStarted.compareAndSet(false, true)) return;
        try {
            Thread t = new Thread(() -> {
                while (true) {
                    try {
                        Thread.sleep(300L);
                        GpuClockGovernor.lockPeakClocks(true);
                    } catch (InterruptedException e) {
                        return;
                    } catch (Throwable ignored) {}
                }
            }, "nfsu2-god-boost");
            t.setDaemon(true);
            t.setPriority(Thread.MAX_PRIORITY);
            t.start();
        } catch (Throwable ignored) {}
    }

    private static byte[] u32(int v) {
        return new byte[] {(byte) v, (byte) (v >> 8), (byte) (v >> 16), (byte) (v >> 24)};
    }

    private static int readU32(byte[] b, int off) {
        return (b[off] & 0xFF) | ((b[off + 1] & 0xFF) << 8)
                | ((b[off + 2] & 0xFF) << 16) | ((b[off + 3] & 0xFF) << 24);
    }

    /**
     * Le e regrava android_registry.dat no formato do runtime:
     * [u32 count] e, por entrada, [u32 nameLen][name][u32 type][u32 size][bytes].
     */
    private static void applyRegistry(File root) throws IOException {
        File file = new File(root, "android_registry.dat");
        LinkedHashMap<String, byte[]> entries = new LinkedHashMap<>();
        if (file.isFile()) {
            byte[] all = readAll(file);
            int off = 0;
            if (all.length >= 4) {
                int count = readU32(all, 0);
                off = 4;
                boolean ok = count >= 0 && count <= 4096;
                for (int i = 0; ok && i < count; i++) {
                    if (off + 4 > all.length) { ok = false; break; }
                    int nameLen = readU32(all, off); off += 4;
                    if (nameLen <= 0 || nameLen > 256 || off + nameLen + 8 > all.length) { ok = false; break; }
                    String name = new String(all, off, nameLen, StandardCharsets.ISO_8859_1);
                    off += nameLen;
                    int type = readU32(all, off); off += 4;
                    int size = readU32(all, off); off += 4;
                    if (size < 0 || size > 65536 || off + size > all.length) { ok = false; break; }
                    byte[] value = new byte[size];
                    System.arraycopy(all, off, value, 0, size);
                    off += size;
                    entries.put(name, value);
                }
            }
        }
        if (entries.isEmpty()) {
            return; // arquivo inexistente ou corrompido: o runtime recria os padroes
        }
        for (String[] kv : REGISTRY_VALUES) {
            entries.put(kv[0], u32(Integer.parseInt(kv[1])));
        }
        if (!entries.containsKey("notfirsttime")) entries.put("notfirsttime", u32(1));
        if (!entries.containsKey("size")) entries.put("size", u32(120));
        if (!entries.containsKey("version")) entries.put("version", u32(1));

        java.io.ByteArrayOutputStream out = new java.io.ByteArrayOutputStream(1024);
        out.write(u32(entries.size()));
        for (Map.Entry<String, byte[]> e : entries.entrySet()) {
            byte[] name = e.getKey().getBytes(StandardCharsets.ISO_8859_1);
            out.write(u32(name.length));
            out.write(name);
            out.write(u32(4)); // REG_DWORD
            out.write(u32(e.getValue().length));
            out.write(e.getValue());
        }
        File tmp = new File(file.getPath() + ".godtmp");
        try (FileOutputStream fos = new FileOutputStream(tmp)) {
            fos.write(out.toByteArray());
        }
        if (!tmp.renameTo(file)) {
            try (FileOutputStream fos = new FileOutputStream(file)) {
                fos.write(out.toByteArray());
            }
            //noinspection ResultOfMethodCallIgnored
            tmp.delete();
        }
        Log.i(TAG, "Registro grafico de performance aplicado (" + entries.size() + " chaves)");
    }

    /**
     * GPUs PowerVR (MediaTek Dimensity 7000/8000/9000, ex. moto g54 5G / MT6855):
     * o DXVK 2.5+ usa command buffers secundarios em GPUs tiling e o driver
     * Vulkan PowerVR quebra em DxvkGraphicsPipeline::createPipeline. Desligar o
     * tilerMode evita o crash (mesmo workaround documentado para PowerVR).
     */
    static boolean isPowerVrGpu() {
        String id = "";
        try { id += android.os.Build.SOC_MODEL + " "; } catch (Throwable ignored) {}
        try { id += android.os.Build.HARDWARE + " "; } catch (Throwable ignored) {}
        id = id.toUpperCase();
        String[] powerVrSocs = {"MT6853", "MT6855", "MT6877", "MT6886", "MT6889", "MT6891",
                "MT6893", "MT6895", "MT6897", "MT6899", "MT6983", "MT6985", "MT6989",
                "MT6991", "MT6993", "POWERVR", "BXM"};
        for (String s : powerVrSocs) if (id.contains(s)) return true;
        return false;
    }

    private static void tuneDxvkConf(File root) {
        File conf = new File(root, "dxvk.conf");
        if (!conf.isFile()) return;
        try {
            String text = new String(readAll(conf), StandardCharsets.ISO_8859_1);
            text = setConf(text, "dxvk.numCompilerThreads", "4");
            text = setConf(text, "dxvk.enableAsync", "True");
            if (isPowerVrGpu()) {
                // Workarounds para o driver Vulkan PowerVR (vulkan.mtk.so):
                // sem command buffers secundarios, sem raw SSBO / FP16 e compilacao
                // sincrona em uma unica thread para evitar o crash em createPipeline.
                text = setConf(text, "dxvk.tilerMode", "False");
                text = setConf(text, "dxvk.useRawSsbo", "False");
                text = setConf(text, "dxvk.enableAsync", "False");
                text = setConf(text, "dxvk.async", "False");
                text = setConf(text, "dxvk.numCompilerThreads", "1");
                text = setConf(text, "d3d9.useFP16", "False");
            }
            text = setConf(text, "d3d9.cachedDynamicBuffers", "True");
            text = setConf(text, "d3d9.cachedWriteOnlyBuffers", "True");
            text = setConf(text, "d3d9.allowDiscard", "True");
            text = setConf(text, "d3d9.allowDoNotWait", "True");
            text = setConf(text, "d3d9.maxFrameLatency", "1");
            text = setConf(text, "d3d9.samplerAnisotropy", "0");
            String updated = text.endsWith("\n") ? text : text + "\n";
            try (FileOutputStream fos = new FileOutputStream(conf)) {
                fos.write(updated.getBytes(StandardCharsets.ISO_8859_1));
            }
        } catch (Throwable t) {
            Log.w(TAG, "dxvk.conf: " + t.getMessage());
        }
    }

    private static String setConf(String text, String key, String value) {
        String line = key + " = " + value;
        String[] rows = text.split("\n", -1);
        boolean replaced = false;
        StringBuilder sb = new StringBuilder(text.length() + 64);
        for (int i = 0; i < rows.length; i++) {
            String row = rows[i];
            String trimmed = row.trim();
            if (trimmed.startsWith(key + " ") || trimmed.startsWith(key + "=") || trimmed.startsWith(key + " =")) {
                if (!replaced) {
                    sb.append(line);
                    replaced = true;
                }
            } else {
                sb.append(row);
            }
            if (i < rows.length - 1) sb.append('\n');
        }
        if (!replaced) {
            if (sb.length() > 0 && sb.charAt(sb.length() - 1) != '\n') sb.append('\n');
            sb.append(line).append('\n');
        }
        return sb.toString();
    }

    private static byte[] readAll(File f) throws IOException {
        try (RandomAccessFile raf = new RandomAccessFile(f, "r")) {
            byte[] data = new byte[(int) Math.min(raf.length(), 1 << 20)];
            raf.readFully(data);
            return data;
        }
    }
}
