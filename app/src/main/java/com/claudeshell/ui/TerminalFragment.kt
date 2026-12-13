package com.claudeshell.ui

import com.claudeshell.ui.viewmodel.TerminalViewModel
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.ServiceConnection
import android.os.Bundle
import android.os.IBinder
import android.view.KeyEvent
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.inputmethod.EditorInfo
import android.widget.TextView
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.fragment.app.viewModels
import androidx.lifecycle.lifecycleScope
import androidx.navigation.fragment.findNavController
import com.claudeshell.R
import com.claudeshell.terminal.TerminalService
import kotlinx.coroutines.launch
import java.io.BufferedReader
import java.io.InputStreamReader

class TerminalFragment : Fragment() {
    private val viewModel: TerminalViewModel by viewModels()
    private var terminalService: TerminalService? = null
    private var isBound = false

    private val serviceConnection = object : ServiceConnection {
        override fun onServiceConnected(name: ComponentName, service: IBinder) {
            val binder = service as TerminalService.LocalBinder
            terminalService = binder.getService()
            terminalService?.setOutputCallback { output ->
                requireActivity().runOnUiThread {
                    appendOutput(output)
                }
            }
            isBound = true
        }

        override fun onServiceDisconnected(name: ComponentName) {
            isBound = false
            terminalService = null
        }
    }

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {
        return inflater.inflate(R.layout.fragment_terminal, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        val toolbar = view.findViewById<androidx.appcompat.widget.Toolbar>(R.id.terminal_toolbar)
        toolbar.title = getString(R.string.terminal)
        toolbar.setNavigationOnClickListener {
            findNavController().navigateUp()
        }
        
        val outputText = view.findViewById<TextView>(R.id.output_text)
        val outputScroll = view.findViewById<android.widget.ScrollView>(R.id.output_scroll)
        
        viewModel.output.observe(viewLifecycleOwner) { output ->
            outputText.text = output
            outputScroll.fullScroll(View.FOCUS_DOWN)
        }
        
        val inputEdit = view.findViewById<com.google.android.material.textfield.TextInputEditText>(R.id.input_edit)
        
        inputEdit.setOnEditorActionListener { _, actionId, _ ->
            if (actionId == EditorInfo.IME_ACTION_SEND) {
                val command = inputEdit.text?.toString() ?: ""
                if (command.isNotBlank()) {
                    appendOutput("$ $command\n", outputText, outputScroll)
                    executeCommand(command)
                    inputEdit.text?.clear()
                }
                true
            } else {
                false
            }
        }
        
        // Bind to terminal service
        val intent = Intent(requireContext(), TerminalService::class.java)
        requireContext().bindService(intent, serviceConnection, Context.BIND_AUTO_CREATE)
    }

    private fun executeCommand(command: String) {
        if (isBound && terminalService != null) {
            terminalService?.executeCommand(command)
        } else {
            // Fallback: execute directly
            lifecycleScope.launch {
                val result = runCommand(command)
                appendOutput(result + "\n")
            }
        }
    }

    private fun appendOutput(text: String, outputText: TextView? = null, outputScroll: android.widget.ScrollView? = null) {
        val tv = outputText ?: view?.findViewById<TextView>(R.id.output_text)
        val sv = outputScroll ?: view?.findViewById<android.widget.ScrollView>(R.id.output_scroll)
        tv?.append(text)
        sv?.fullScroll(View.FOCUS_DOWN)
    }

    private fun runCommand(command: String): String {
        return try {
            val process = Runtime.getRuntime().exec(arrayOf("/system/bin/sh", "-c", command))
            val reader = BufferedReader(InputStreamReader(process.inputStream))
            val errorReader = BufferedReader(InputStreamReader(process.errorStream))
            val output = StringBuilder()
            var line: String?
            while (reader.readLine().also { line = it } != null) {
                output.append(line).append("\n")
            }
            while (errorReader.readLine().also { line = it } != null) {
                output.append("[stderr] ").append(line).append("\n")
            }
            process.waitFor()
            output.toString()
        } catch (e: Exception) {
            "Error: ${e.message}\n"
        }
    }

    override fun onDestroyView() {
        if (isBound) {
            requireContext().unbindService(serviceConnection)
            isBound = false
        }
        super.onDestroyView()
    }
}
