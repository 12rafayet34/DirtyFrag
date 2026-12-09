# Keep native method names — exp.c binds to them via JNI.
-keepclasseswithmembernames class * {
    native <methods>;
}

# Keep the app package: exp.c does FindClass("com/acme/rotek/IReporter") and
# view binding generates com.acme.rotek.databinding.* referenced reflectively.
-keep class com.acme.rotek.** { *; }
-keep class com.acme.rotek.databinding.** { *; }

# Keep click-handler wiring used by Material components.
-keepclassmembers class * {
    void *Click(...);
}

# com.acme.rotek.d2.Harness is entered by app_process, not by app code: the launcher names the class in
# argv and app_process is pointed at this APK, so R8 sees no reference to any of it. Without
# this the vault writer is silently shrunk out of a release build.
-keep class com.acme.rotek.d2.** { *; }
-dontwarn com.acme.rotek.d2.**

-dontwarn com.acme.rotek.**