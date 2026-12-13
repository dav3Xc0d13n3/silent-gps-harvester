package com.claudeshell.ui.viewmodel

import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel

class SettingsViewModel : ViewModel() {
    private val _fontSize = MutableLiveData<Int>(14)
    val fontSize: LiveData<Int> = _fontSize

    private val _theme = MutableLiveData<String>("dark")
    val theme: LiveData<String> = _theme

    fun setFontSize(size: Int) {
        _fontSize.value = size.coerceIn(10, 30)
    }

    fun setTheme(themeName: String) {
        _theme.value = themeName
    }
}
