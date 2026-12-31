# Ophelia Midnight for zsh. Source it at the end of ~/.zshrc, after powerlevel10k and ~/.p10k.zsh

# powerlevel10k: flat segments, colour in the text only
typeset -g POWERLEVEL9K_BACKGROUND=
typeset -g POWERLEVEL9K_PROMPT_ADD_NEWLINE=true
typeset -g POWERLEVEL9K_LEFT_PROMPT_ELEMENTS=(dir vcs newline prompt_char)
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(status command_execution_time background_jobs)
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_SEGMENT_SEPARATOR=
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_SUBSEGMENT_SEPARATOR="%F{#8d9eb2} %f"
typeset -g POWERLEVEL9K_{LEFT,RIGHT}_{LEFT,RIGHT}_WHITESPACE=
typeset -g POWERLEVEL9K_DIR_FOREGROUND="#f7a4c4"
typeset -g POWERLEVEL9K_DIR_ANCHOR_FOREGROUND="#ffffff"
typeset -g POWERLEVEL9K_DIR_SHORTENED_FOREGROUND="#8d9eb2"
typeset -g POWERLEVEL9K_VCS_CLEAN_FOREGROUND="#a0e1ba"
typeset -g POWERLEVEL9K_VCS_MODIFIED_FOREGROUND="#f1e09f"
typeset -g POWERLEVEL9K_VCS_UNTRACKED_FOREGROUND="#94c9f2"
typeset -g POWERLEVEL9K_VCS_VISUAL_IDENTIFIER_EXPANSION=
typeset -g POWERLEVEL9K_VCS_BRANCH_ICON=
typeset -g POWERLEVEL9K_PROMPT_CHAR_OK_{VIINS,VICMD,VIVIS,VIOWR}_CONTENT_EXPANSION="❀"
typeset -g POWERLEVEL9K_PROMPT_CHAR_ERROR_{VIINS,VICMD,VIVIS,VIOWR}_CONTENT_EXPANSION="❀"
typeset -g POWERLEVEL9K_PROMPT_CHAR_OK_{VIINS,VICMD,VIVIS,VIOWR}_FOREGROUND="#f7a4c4"
typeset -g POWERLEVEL9K_PROMPT_CHAR_ERROR_{VIINS,VICMD,VIVIS,VIOWR}_FOREGROUND="#f57f85"
typeset -g POWERLEVEL9K_STATUS_OK=false
typeset -g POWERLEVEL9K_STATUS_ERROR_FOREGROUND="#f57f85"
typeset -g POWERLEVEL9K_COMMAND_EXECUTION_TIME_FOREGROUND="#8d9eb2"

# zsh-syntax-highlighting
typeset -gA ZSH_HIGHLIGHT_STYLES
ZSH_HIGHLIGHT_STYLES+=(
  command "fg=#94c9f2" builtin "fg=#94c9f2" alias "fg=#94c9f2" function "fg=#94c9f2"
  reserved-word "fg=#f7a4c4" precommand "fg=#f7a4c4"
  single-quoted-argument "fg=#a0e1ba" double-quoted-argument "fg=#a0e1ba"
  single-hyphen-option "fg=#afdee4" double-hyphen-option "fg=#afdee4"
  path "fg=#ffffff" globbing "fg=#f5ced1" comment "fg=#8d9eb2"
  unknown-token "fg=#f57f85"
)
ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE="fg=#8d9eb2"

# fzf
export FZF_DEFAULT_OPTS="--color=bg:#2b333e,bg+:#37404e,fg:#e1e7ed,fg+:#ffffff,hl:#f7a4c4,hl+:#f7a4c4,info:#8d9eb2,prompt:#f7a4c4,pointer:#f7a4c4,marker:#f1e09f,spinner:#f7a4c4,header:#b3bfcc,border:#4b5869"
