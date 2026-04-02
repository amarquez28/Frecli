autoload -Uz add-zsh-hook
add-zsh-hook preexec frecli_preexec

frecli_preexec() {
    command=$1
    if [[ "$command" != frecli* ]]; then
        (frecli log "$command"&) 2>/dev/null
    fi
}
