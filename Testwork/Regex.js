"use strict";
// const createQueryParams = (obj: Record<string, string | number>): string => {
//   let xx = Object.entries(obj)
//   let _res = '?'
//   for (const [key, val] of xx){
//     _res += key + '=' + val + '&'
//   }
//   return _res.replace(/[&]$/, '')
// }
// console.log("Created Queries", createQueryParams(_dev))
Object.defineProperty(exports, "__esModule", { value: true });
/**
 * JS => (?<name>\w+) reuse (\k<name>)
 * Py => (?P<name>) reuse (?P=name)
 */
// let ttt = "-T!osin Emmanuel Jos@eph-"
// console.log(ttt.replace(/[^a-z0-9\s]+/ig, ''))
let tag = "   tosin>Jaize,Jun/Emmanuel, Apr-Joe tag  user_tosin  ";
let x = tag.trim().split(/\W+/);
let k = x.map(r => r.replace(/\b\w/, u => "#" + u.toUpperCase()));
// console.log(x, k) 
// let tesingtag = ("way_to_go").replace(/\b\w|[_]\B\w/g, u => u.toUpperCase()) // Way_To_Go
// console.log("See....", tesingtag)
let reResult = ("way_to _go").match(/\b(?<name>\w+)/); // way_to  // reResult?.groups!['name']
// console.log("See....", reResult, reResult![0])
let complex = ("tosin-emmanuel-joseph").replace(/[E-m]/g, ''); //.replace(/(?<=(-))\b\w/g, u => u.toUpperCase()).replace(/\W/g, '') // tosinEmmanuelJoseph
console.log('Complex...', complex);
// | e-m = tosn-Eanu-Josp (Removes from e - m lowercase) 
// | E-m = tosn-nu-osp (Removes E - m both cases) 
// | E-M = tosin-mmanuel-oseph (Removes from E - M  all uppercase)
// //d => indices /^$/m => multiline /./s => newline //u => unicode //g => global //i => ignoreCase or caseInsensitive      
// let advance = ("dreadstres").match(/(d).*?\1(s).*?\2/)
// console.log("Advance....", advance, advance![0])
let checkTest = /(d).+\1(s).+\2/.test("dreadstres"); // true
console.log("Check....", checkTest);
// const testSub = ("cloudinary://410974248267172:yI7FV-H6DsQD-HX0SkjBpgoLfdo@tosin-manie").match(/cloudinary:\/\/(?<num>\d+):(?<id>[A-z0-9-]+)@(?<name>[a-z-]+)/)
// const testSub = ("cloudinary://436359148267172:uI7EK-J6RqED-zX0SkSGpgvLfdo@tosin-manie").match(/(?<=[a-z://]+)(?<num>\d+):(?<id>[A-z0-9-]+)@(?<name>[a-z-]+)/)
const testSub = ("cloudinary://436359148267172:uI7EK-J6RqED-zX0SkSGpgvLfdo@tosin-manie").match(/(?<=(cloudinary:\/\/))(?<num>\d+):(?<id>[A-Za-z0-9-]+)@(?<name>[a-z-]+)/);
console.log(`\nNum: ${testSub?.groups?.num}\nId: ${testSub?.groups?.id}\nName: ${testSub?.groups?.name}`);
// const testSub = /(?<=(cloudinary:\/\/))(?=(\d{15}))/.test("cloudinary://436359148267172:uI7EK-J6RqED-zX0SkSGpgvLfdo@tosin-manie")
// console.log(testSub)
// Implementing callback function
const main = (name, age, callback) => {
    callback(name, age);
    // return callback(name, age)
    return `My name is ${name} i am ${age} years old!`;
};
const dis = main('Tosin', 10, (n, a) => {
    // return `My name is ${n} i am ${a} years old!`
    console.log('From Callback', `My name is ${n} i am ${a} years old!`);
});
console.log("From return in main...", dis);
//# sourceMappingURL=Regex.js.map