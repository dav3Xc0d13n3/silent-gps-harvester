package com.claudeshell.ui.viewmodel

import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

class TerminalViewModel : ViewModel() {
    private val _output = MutableLiveData<String>("")
    val output: LiveData<String> = _output

    private val _isConnected = MutableLiveData<Boolean>(false)
    val isConnected: LiveData<Boolean> = _isConnected

    private val _currentDirectory = MutableLiveData<String>("/")
    val currentDirectory: LiveData<String> = _currentDirectory

    fun appendOutput(text: String) {
        _output.value = (_output.value ?: "") + text
    }

    fun setConnected(connected: Boolean) {
        _isConnected.value = connected
    }

    fun setCurrentDirectory(dir: String) {
        _currentDirectory.value = dir
    }

    fun clearOutput() {
        _output.value = ""
    }
}
