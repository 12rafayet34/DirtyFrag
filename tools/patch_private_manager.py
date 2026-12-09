import sys

# Private (TileBlitz) manager support: it ships the ksud daemon as libtile.so
# instead of libksud.so, and its package is com.acme.tileblitz.

er = "app/src/main/java/com/acme/rotek/ExploitRunner.java"
s = open(er, encoding="utf-8").read()

old = '''    static boolean hasKsud(android.content.pm.ApplicationInfo app) {
        return app.nativeLibraryDir != null
                && new File(app.nativeLibraryDir, "libksud.so").exists();
    }
'''
new = '''    static boolean hasKsud(android.content.pm.ApplicationInfo app) {
        return app.nativeLibraryDir != null
                && (new File(app.nativeLibraryDir, "libksud.so").exists()
                    || new File(app.nativeLibraryDir, "libtile.so").exists());
    }

    /** libksud.so, or the renamed private daemon libtile.so. */
    static File ksudLib(android.content.pm.ApplicationInfo app) {
        File lib = new File(app.nativeLibraryDir, "libksud.so");
        if (!lib.exists()) lib = new File(app.nativeLibraryDir, "libtile.so");
        return lib;
    }
'''
assert old in s, "ExploitRunner.hasKsud anchor missing"
s = s.replace(old, new, 1)

old = '        stageBin(ctx, new File(app.nativeLibraryDir, "libksud.so"), "ksud");'
new = '        stageBin(ctx, ksudLib(app), "ksud");'
assert old in s, "stageAssets anchor missing"
s = s.replace(old, new, 1)
open(er, "w", encoding="utf-8").write(s)
print("patched", er)

ma = "app/src/main/java/com/acme/rotek/MainActivity.java"
s = open(ma, encoding="utf-8").read()
old = '            if (!new File(ai.nativeLibraryDir, "libksud.so").exists()) continue;'
new = ('            if (!new File(ai.nativeLibraryDir, "libksud.so").exists()\n'
       '                    && !new File(ai.nativeLibraryDir, "libtile.so").exists()) continue;')
assert old in s, "MainActivity.scanSuManagers anchor missing"
s = s.replace(old, new, 1)
open(ma, "w", encoding="utf-8").write(s)
print("patched", ma)
