package com.claudeshell.ui.viewmodel

import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

data class ApiConfig(
    val id: String = "",
    val name: String = "",
    val baseUrl: String = "https://api.anthropic.com",
    val apiKey: String = "",
    val model: String = "claude-3-opus-20240229",
    val isActive: Boolean = false
)

class ApiConfigViewModel : ViewModel() {
    private val _configs = MutableLiveData<List<ApiConfig>>(emptyList())
    val configs: LiveData<List<ApiConfig>> = _configs

    private val _activeConfig = MutableLiveData<ApiConfig?>(null)
    val activeConfig: LiveData<ApiConfig?> = _activeConfig

    fun addConfig(config: ApiConfig) {
        _configs.value = (_configs.value ?: emptyList()) + config
    }

    fun updateConfig(config: ApiConfig) {
        _configs.value = (_configs.value ?: emptyList()).map { if (it.id == config.id) config else it }
    }

    fun deleteConfig(id: String) {
        _configs.value = (_configs.value ?: emptyList()).filter { it.id != id }
        if (_activeConfig.value?.id == id) {
            _activeConfig.value = null
        }
    }

    fun setActiveConfig(config: ApiConfig?) {
        _activeConfig.value = config
    }
}
