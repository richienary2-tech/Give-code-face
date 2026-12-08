Pseudocode for my Python code

START

INPUT user_name

INPUT student (yes/no)

INPUT distance(in kilometers)

INPUT peak_time

IF distance <=0 THEN

     DISPLAY distance can not be zero or negative
   
ELSE IF student is empty or peak_time is empty or user_name is empty THEN

     DISPLAY please enter all required information 
   
ELSE IF student is NOT yes AND student is NOT no THEN

    DISPLAY please enter yes or no for student
   
ELSE IF peak_time is NOT yes AND peak_time is NOT no THEN

    DISPLAY please enter yes or no for the peak time
   
ELSE

    DISPLAY Thank you for providing the right information. Calculating your fare...
    
    IF peak_time is yes AND student is yes THEN
        CALCULATE transport_fare using 1.5 per kilometer
        CALCULATE discount_amount using 1.5 as discount_percent
        CALCULATE user_fare by subtracting discount_amount from transport_fare
        DISPLAY user_name, your fare with discount is user_fare
        
    ELSEIF student is yes AND peak_time is no THEN 
         CALCULATE transport_fare using 2.5 per kilometer
        CALCULATE discount_amount using 0.5 as discount_percent
        CALCULATE user_fare by subtracting discount_amount from transport_fare
        DISPLAY user_name, your fare with discount is user_fare
        
    ELSEIF student is no and peak_time is yes THEN 
         CALCULATE transport_fare using 3.5 per kilometer
        CALCULATE discount_amount using 0.5 as discount_percent
        CALCULATE user_fare by subtracting discount_amount from transport_fare
        DISPLAY user_name, your fare with discount is user_fare
     ELSE 
         CALCULATE transport_fare using 4.5 per kilometer
         DISPLAY user_name, your fare without discount is user_fare
         
   ENDIF
   
ENDIF

END

