autoload -Uz add-zsh-hook
add-zsh-hook preexec frecli_preexec
add-zsh-hook precmd frecli_precmd

_FRECLI_BIN="/Users/alexmarquez/development/frecli/.venv/bin/frecli"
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
        ($_FRECLI_BIN log "$_frecli_cmd"&) 2>/dev/null
    fi
    _frecli_cmd=""
}

fr(){
    local choice_file="/tmp/frecli_choice"
    rm -f "$choice_file"
    $_FRECLI_BIN run
    if [[ -f "$choice_file" ]]; then
        local cmd=$(cat "$choice_file")
        rm -f "$choice_file"
        if [[ -n "$cmd" ]]; then
            eval "$cmd"
        fi
    fi
}
