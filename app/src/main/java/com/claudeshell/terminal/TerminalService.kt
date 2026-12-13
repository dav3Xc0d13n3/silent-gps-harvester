package com.claudeshell.terminal

import android.app.Service
import android.content.Intent
import android.os.Binder
import android.os.IBinder
import android.util.Log
import java.io.BufferedReader
import java.io.InputStreamReader
import java.io.OutputStreamWriter

class TerminalService : Service() {
    private var process: Process? = null
    private var outputReader: BufferedReader? = null
    private var inputWriter: OutputStreamWriter? = null
    private var outputCallback: ((String) -> Unit)? = null
    private var isRunning = false
    private val binder = LocalBinder()

    inner class LocalBinder : Binder() {
        fun getService(): TerminalService = this@TerminalService
    }

    override fun onBind(intent: Intent): IBinder = binder

    override fun onCreate() {
        super.onCreate()
        startShell()
    }

    private fun startShell() {
        try {
            process = Runtime.getRuntime().exec("/system/bin/sh")
            outputReader = BufferedReader(InputStreamReader(process!!.inputStream))
            inputWriter = OutputStreamWriter(process!!.outputStream)
            isRunning = true
            
            Thread {
                while (isRunning && !Thread.currentThread().isInterrupted) {
                    val line = outputReader?.readLine()
                    if (line != null) {
                        outputCallback?.invoke(line + "\n")
                    } else {
                        break
                    }
                }
            }.start()
            
            Log.d("TerminalService", "Shell started")
        } catch (e: Exception) {
            Log.e("TerminalService", "Failed to start shell", e)
        }
    }

    fun executeCommand(command: String) {
        try {
            inputWriter?.write(command + "\n")
            inputWriter?.flush()
        } catch (e: Exception) {
            Log.e("TerminalService", "Failed to execute command", e)
        }
    }

    fun setOutputCallback(callback: (String) -> Unit) {
        outputCallback = callback
    }

    override fun onDestroy() {
        isRunning = false
        try {
            inputWriter?.write("exit\n")
            inputWriter?.flush()
            process?.destroy()
            outputReader?.close()
            inputWriter?.close()
        } catch (e: Exception) {
            Log.e("TerminalService", "Error stopping shell", e)
        }
        super.onDestroy()
    }
}
