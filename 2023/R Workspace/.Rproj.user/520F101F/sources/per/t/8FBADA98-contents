library("tidyverse")

input = read.table(file = '/Users/ecurtis/Documents/AoC/2023/input_1_1.txt', header = FALSE)
input_df = as.data.frame.matrix(input) 
         
# Part 1 solution
for (i in nrow(input_df) {
  num = extract_numeric(i)
  first = str_extract(num, "^\\d")
  last = str_extract(num, "\\d$")
  
  combined = as.numeric(paste(first, last, sep = ""))
  input_df$num = combined
  
}

sum(input_df$num)

input_df = data.frame(V1 =c('two1nine',
                      'abcone2threexyz',
                      'xtwone3four',
                      '4nineeightseven2',
                      'zoneight234',
                      '7pqrstsixteen'))

input_df = input_df %>% 
  mutate(first = as.numeric(str_extract(extract_numeric(V1), "^\\d")),
         last = as.numeric(str_extract(extract_numeric(V1), "\\d$")),
         combined = as.numeric(paste(first, last, sep = "")),
         first_digit = unlist(pmin(str_locate(V1, "1"), str_locate(V1, "2"), str_locate(V1, "3"), str_locate(V1, "4"), str_locate(V1, "5"),
                          str_locate(V1, "6"), str_locate(V1, "7"), str_locate(V1, "8"), str_locate(V1, "9"), na.rm = TRUE)),
         last_digit = unlist(pmax(stringi::stri_locate_last(V1, fixed = "1"), stringi::stri_locate_last(V1, fixed = "2"), stringi::stri_locate_last(V1, fixed = "3"),
                         stringi::stri_locate_last(V1, fixed = "4"), stringi::stri_locate_last(V1, fixed = "5"), stringi::stri_locate_last(V1, fixed = "6"),
                         stringi::stri_locate_last(V1, fixed = "7"), stringi::stri_locate_last(V1, fixed = "8"), stringi::stri_locate_last(V1, fixed = "9"), na.rm = TRUE)),
         first_str = unlist(pmin(str_locate(V1, "one"), str_locate(V1, "two"), str_locate(V1, "three"), str_locate(V1, "four"), str_locate(V1, "five"),
                         str_locate(V1, "six"), str_locate(V1, "seven"), str_locate(V1, "eight"), str_locate(V1, "nine"), na.rm = TRUE)),
         last_str = unlist(pmax(stringi::stri_locate_last(V1, fixed = "one"), stringi::stri_locate_last(V1, fixed = "two"), stringi::stri_locate_last(V1, fixed = "three"),
                         stringi::stri_locate_last(V1, fixed = "four"), stringi::stri_locate_last(V1, fixed = "five"), stringi::stri_locate_last(V1, fixed = "six"),
                         stringi::stri_locate_last(V1, fixed = "seven"), stringi::stri_locate_last(V1, fixed = "eight"), stringi::stri_locate_last(V1, fixed = "nine"), na.rm = TRUE)),
         first_sub = substr(V1, as.numeric(first_str), as.numeric(first_str)+2),
         last_sub = substr(V1, as.numeric(last_str), as.numeric(last_str)+2),
         first_str_num = case_when(first_sub == "one" ~ 1, first_sub == "two" ~ 2, first_sub == "thr" ~ 3, first_sub == "fou" ~ 4, first_sub == "fiv" ~ 5,
                                   first_sub == "six" ~ 6, first_sub == "sev" ~ 7, first_sub == "eig" ~ 8, first_sub == "nin" ~ 9),
         last_str_num = case_when(last_sub == "one" ~ 1, last_sub == "two" ~ 2, last_sub == "thr" ~ 3, last_sub == "fou" ~ 4, last_sub == "fiv" ~ 5,
                                   last_sub == "six" ~ 6, last_sub == "sev" ~ 7, last_sub == "eig" ~ 8, last_sub == "nin" ~ 9),
         final_first = ifelse((is.na(first_str) | (first_digit < first_str)), first, first_str_num),
         final_last = ifelse((is.na(last_str) | (last_digit > last_str)), last, last_str_num),
         final_combined = 10*final_first + final_last)

trim = input_df %>% select(V1, final_combined)

total = 0
for (num in input_df$final_combined) {
  print(as.numeric(num))
  total = total + as.numeric(num)
}

