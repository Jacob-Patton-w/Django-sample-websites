function You_sure(){
    var check = confirm("Are You Sure?");
    return check;
  }

  function check_bin(){
    var check = [document.getElementById('1000').checked, document.getElementById('0100').checked, document.getElementById('0010').checked, document.getElementById('0001').checked];
    final = 0;
    for(var item of check){
        if(item == true){
            final++;
        }
    }
    if (final!=3 || check[1] == false){
        alert("this is not equal to 7 in binary");
    }
    else{
        alert("Good Job!");
    }
  }

  function Validate_PWD(){
    var password = document.getElementById('password').value;
    //you can use search, replace test.replace
    var update = document.getElementById("submit");
    
    var minLength = 10;
    var hasNumber = /\d/.test(password);
    var hasLetter = /[a-zA-Z]/.test(password);
    var hasSpecialChar = /[!@#$%^&*(),.?":{}|<>]/.test(password);
    var numberCount = (password.match(/\d/g) || []).length;//.match returns  an array with the matches. The match() method returns null if no match is found.
    var letterCount = (password.match(/[a-zA-z]/g) || []).length;
    var specialCharCount = (password.match(/[!@#$%^&*(),.?":{}|<>]/g) || []).length;

    if (password.length < minLength){
        Display_result('Password must be at least ' + minLength + ' characters long');
        update.innerHTML = ("Cannot submit yet");
        return false;
    }
    else if (!hasNumber){
        Display_result('Password must contain at least one number');
        update.innerHTML = ("Cannot submit yet");
        return false;
    }
    else if( !hasLetter){
            Display_result('Password must contain at least one letter');
            update.innerHTML = ("Cannot submit yet");
            return false
        }
    else if( !hasSpecialChar){
        Display_result('Password must contain at least one special character')
        update.innerHTML = ("Cannot submit yet");

        return false;
    }
    else if (document.getElementById("postal_code").innerHTML[1] =='h'){
        Display_result("Password has passed validation?");
        update.innerHTML = ("<input type='submit' value = 'Submit Form'></input>");

        return true;
        
    }
    else{
       Display_result('Postal Code must be valid');
       update.innerHTML = ("Cannot submit yet");
       return false;
    }
  }

 function Display_result(passed_text){
    var update = document.getElementById("result");
    update.innerHTML = (passed_text);
  }

  function Validate_PC(){
    let pst = prompt("Please enter your postal code")
    pattern = /^[A-Za-z]\d[A-Za-z]\d[A-Za-z]\d$/;
    if(pattern.test(pst)){
        alert("Good Postal code!");
        document.getElementById('postal_code').innerHTML = ("<input type = 'text' value =",pst,"readonly");
        Validate_PWD();
    }
    else{
        alert("Bad Postal code")
    }
}