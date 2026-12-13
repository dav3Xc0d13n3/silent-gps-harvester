# Keep all classes for reflection/serialization
-keep class com.claudeshell.** { *; }
-keep interface com.claudeshell.** { *; }

# Keep Kotlin metadata
-keep class kotlin.Metadata { *; }
-keep class kotlin.coroutines.** { *; }
-keep class kotlinx.coroutines.** { *; }

# Keep serialization
-keep class kotlinx.serialization.** { *; }
-keep class kotlinx.serialization.** { *; }
-keep @kotlinx.serialization.Serializable class * { *; }

# Keep OkHttp/Retrofit
-keep class okhttp3.** { *; }
-keep class retrofit2.** { *; }
-keep interface retrofit2.** { *; }
-dontwarn okhttp3.**
-dontwarn retrofit2.**

# Keep Okio
-keep class okio.** { *; }
-dontwarn okio.**

# Keep Kotlinx serialization
-keep class kotlinx.serialization.** { *; }
-dontwarn kotlinx.serialization.**

# Keep Kotlinx Coroutines
-keep class kotlinx.coroutines.** { *; }
-dontwarn kotlinx.coroutines.**

# Keep Java WebSocket
-keep class org.java_websocket.** { *; }
-dontwarn org.java_websocket.**

# Keep Termux libterm
-keep class com.termux.libterm.** { *; }
-dontwarn com.termux.libterm.**

# Keep JPty
-keep class com.github.kwhat.jpty.** { *; }
-dontwarn com.github.kwhat.jpty.**

# Keep Apache Commons
-keep class org.apache.commons.** { *; }
-dontwarn org.apache.commons.**

# Keep Room
-keep class androidx.room.** { *; }
-keep @androidx.room.Entity class *
-keep @androidx.room.Dao interface *
-dontwarn androidx.room.**

# Keep Security/Crypto
-keep class androidx.security.crypto.** { *; }
-keep class androidx.biometric.** { *; }
-dontwarn androidx.security.crypto.**
-dontwarn androidx.biometric.**

# Keep Room
-keep class * extends androidx.room.Entity { *; }

# Keep annotations
-keep @interface kotlinx.serialization.Serializable
-keep @interface androidx.room.Entity
-keep @interface androidx.room.Dao
-keep @interface androidx.room.Database

# Keep Timber
-keep class timber.log.Timber { *; }

# Keep OkHttp
-keep class okhttp3.** { *; }
-keep interface okhttp3.** { *; }
-dontwarn okhttp3.**

# Keep Retrofit
-keep class retrofit2.** { *; }
-keep interface retrofit2.** { *; }
-dontwarn retrofit2.**

# Keep Kotlinx Serialization
-keep class kotlinx.serialization.** { *; }
-keepclassmembers class * {
    @kotlinx.serialization.Serializable *;
}

# Keep WebSocket
-keep class org.java_websocket.** { *; }
-keep interface org.java_websocket.** { *; }

# Keep for reflection
-keepclassmembers class * {
    @kotlinx.serialization.Serializable <fields>;
}

# Keep enum values
-keepclassmembers enum * {
    public static **[] values();
    public static ** valueOf(java.lang.String);
}

# Don't warn about missing classes
-dontwarn java.nio.file.**
-dontwarn java.nio.channels.**
-dontwarn java.lang.invoke.**
-dontwarn java.lang.module.**