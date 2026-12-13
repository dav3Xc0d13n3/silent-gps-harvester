package com.claudeshell.ui

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import com.claudeshell.R

class MainFragment : Fragment() {

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {
        return inflater.inflate(R.layout.fragment_main, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        
        view.findViewById<android.widget.Button>(R.id.btn_new_terminal).setOnClickListener {
            findNavController().navigate(R.id.action_main_to_terminal)
        }
        
        view.findViewById<android.widget.Button>(R.id.btn_settings).setOnClickListener {
            // TODO: Open settings
        }
        
        view.findViewById<android.widget.Button>(R.id.btn_api_config).setOnClickListener {
            // TODO: Open API config
        }
    }
}
