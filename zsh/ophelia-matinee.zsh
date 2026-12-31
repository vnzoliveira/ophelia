# Ophelia Matinee for zsh. Source it at the end of ~/.zshrc, after powerlevel10k and ~/.p10k.zsh

# powerlevel10k: flat segments, colour in the text only
typeset -g POWERLEVEL9K_BACKGROUND=
typeset -g POWERLEVEL9K_PROMPT_ADD_NEWLINE=true
typeset -g POWERLEVEL9K_LEFT_PROMPT_ELEMENTS=(dir vcs newline prompt_char)
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(status command_execution_time background_jobs)
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_SEGMENT_SEPARATOR=
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_SUBSEGMENT_SEPARATOR="%F{#617284} %f"
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_{LEFT,RIGHT}_WHITESPACE=
typeset -g POWERLEVEL9K_DIR_FOREGROUND="#c53377"
typeset -g POWERLEVEL9K_DIR_ANCHOR_FOREGROUND="#171e2b"
typeset -g POWERLEVEL9K_DIR_SHORTENED_FOREGROUND="#617284"
typeset -g POWERLEVEL9K_VCS_CLEAN_FOREGROUND="#0d7f50"
typeset -g POWERLEVEL9K_VCS_MODIFIED_FOREGROUND="#8f6807"
typeset -g POWERLEVEL9K_VCS_UNTRACKED_FOREGROUND="#2a73b0"
typeset -g POWERLEVEL9K_VCS_VISUAL_IDENTIFIER_EXPANSION=
typeset -g POWERLEVEL9K_VCS_BRANCH_ICON=
typeset -g POWERLEVEL9K_PROMPT_CHAR_OK_{VIINS,VICMD,VIVIS,VIOWR}_CONTENT_EXPANSION="❀"
typeset -g POWERLEVEL9K_PROMPT_CHAR_ERROR_{VIINS,VICMD,VIVIS,VIOWR}_CONTENT_EXPANSION="❀"
typeset -g POWERLEVEL9K_PROMPT_CHAR_OK_{VIINS,VICMD,VIVIS,VIOWR}_FOREGROUND="#c53377"
typeset -g POWERLEVEL9K_PROMPT_CHAR_ERROR_{VIINS,VICMD,VIVIS,VIOWR}_FOREGROUND="#d12b3c"
typeset -g POWERLEVEL9K_STATUS_OK=false
typeset -g POWERLEVEL9K_STATUS_ERROR_FOREGROUND="#d12b3c"
typeset -g POWERLEVEL9K_COMMAND_EXECUTION_TIME_FOREGROUND="#617284"

# zsh-syntax-highlighting
typeset -gA ZSH_HIGHLIGHT_STYLES
ZSH_HIGHLIGHT_STYLES+=(
  command "fg=#2a73b0" builtin "fg=#2a73b0" alias "fg=#2a73b0" function "fg=#2a73b0"
  reserved-word "fg=#c53377" precommand "fg=#c53377"
  single-quoted-argument "fg=#0d7f50" double-quoted-argument "fg=#0d7f50"
  single-hyphen-option "fg=#187a84" double-hyphen-option "fg=#187a84"
  path "fg=#171e2b" globbing "fg=#a45862" comment "fg=#617284"
  unknown-token "fg=#d12b3c"
)
ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE="fg=#617284"

# fzf
export FZF_DEFAULT_OPTS="--color=bg:#f4f8fc,bg+:#e7f0f7,fg:#2d394a,fg+:#171e2b,hl:#c53377,hl+:#c53377,info:#617284,prompt:#c53377,pointer:#c53377,marker:#8f6807,spinner:#c53377,header:#4b596c,border:#c9dcec"
