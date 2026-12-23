

const alphapets = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";





function generateKey(str, key) {
    const result = [];
    for (let i = 0; i < str.length; i++) {
        result.push(key[i % key.length]);
    }
    return result.join("");
}

function cipherText(str, key) {
    str= str.toUpperCase();
    let result = "";
    for (let i = 0; i < str.length; i++) {
        if (/[A-Z]/.test(str[i])) {
           let EKey=((str.charCodeAt(i) - 65 + key.charCodeAt(i) - 65) % 26)
            result +=alphapets[EKey];
        } else {
            result += str[i];
        }
    }
    return result;
}

function decriptText(str, key) {
    str= str.toUpperCase();
    let result = "";
    for (let i = 0; i < str.length; i++) {
        if (/[A-Z]/.test(str[i])) {
           let EKey;
           if((str.charCodeAt(i) - 65) >(key.charCodeAt(i) - 65)){
                EKey =(((str.charCodeAt(i) - 65) - (key.charCodeAt(i) - 65)) % 26)
           }else{
            EKey =((((str.charCodeAt(i) - 65) - (key.charCodeAt(i) - 65))+26) % 26)
           }
           console.log(EKey,"key");
            result +=alphapets[EKey];
        } else {
            result += str[i];
        }
    }
    return result;
}
