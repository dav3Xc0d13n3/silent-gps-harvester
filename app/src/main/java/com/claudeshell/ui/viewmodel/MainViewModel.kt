package com.claudeshell.ui.viewmodel

import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

class MainViewModel : ViewModel() {
    private val _sessions = MutableLiveData<List<String>>(emptyList())
    val sessions: LiveData<List<String>> = _sessions

    fun addSession(name: String) {
        _sessions.value = (_sessions.value ?: emptyList()) + name
    }

    fun removeSession(name: String) {
        _sessions.value = (_sessions.value ?: emptyList()).filter { it != name }
    }

    fun clearSessions() {
        _sessions.value = emptyList()
    }
}
