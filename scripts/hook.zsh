autoload -Uz add-zsh-hook
add-zsh-hook preexec frecli_preexec 
add-zsh-hook precmd frecli_precmd

_frecli_cmd=""

frecli_preexec() {
    command=$1
    if [[ "$command" != frecli* ]]; then
        _frecli_cmd=$command
    fi
}

frecli_precmd(){
    local exit_code=$?
    if [[ $exit_code -eq 0 ]] && [[ -n "$_frecli_cmd" ]]; then
        (frecli log "$_frecli_cmd"&) 2>/dev/null
    fi
    _frecli_cmd=""
}


