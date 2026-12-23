// let string1=new MyString("Zoho Schools Schools Zoho")
// console.log(string1.mySearch("Schools"))

const text = "GEEKS FOR GEEKS";
const keyword = "AYUSH";
const alphapets = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

let mukesh = "edwfer";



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



const upperText = text.toUpperCase();
const upperKeyword = keyword.toUpperCase();
const key = generateKey(upperText, upperKeyword);
const cipher = cipherText(upperText, key);
const dText = decriptText(cipher, key);

console.log("Key : " + key);
console.log("Ciphertext : " + cipher);
console.log("decriptText : " + dText);
