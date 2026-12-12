// Auto-generated. Do not edit!

// (in-package robot.msg)


"use strict";

const _serializer = _ros_msg_utils.Serialize;
const _arraySerializer = _serializer.Array;
const _deserializer = _ros_msg_utils.Deserialize;
const _arrayDeserializer = _deserializer.Array;
const _finder = _ros_msg_utils.Find;
const _getByteLength = _ros_msg_utils.getByteLength;

//-----------------------------------------------------------

class my {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.Nom = null;
      this.Prenom = null;
      this.age = null;
      this.score = null;
      this.Time = null;
    }
    else {
      if (initObj.hasOwnProperty('Nom')) {
        this.Nom = initObj.Nom
      }
      else {
        this.Nom = '';
      }
      if (initObj.hasOwnProperty('Prenom')) {
        this.Prenom = initObj.Prenom
      }
      else {
        this.Prenom = '';
      }
      if (initObj.hasOwnProperty('age')) {
        this.age = initObj.age
      }
      else {
        this.age = 0;
      }
      if (initObj.hasOwnProperty('score')) {
        this.score = initObj.score
      }
      else {
        this.score = 0;
      }
      if (initObj.hasOwnProperty('Time')) {
        this.Time = initObj.Time
      }
      else {
        this.Time = 0.0;
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type my
    // Serialize message field [Nom]
    bufferOffset = _serializer.string(obj.Nom, buffer, bufferOffset);
    // Serialize message field [Prenom]
    bufferOffset = _serializer.string(obj.Prenom, buffer, bufferOffset);
    // Serialize message field [age]
    bufferOffset = _serializer.uint8(obj.age, buffer, bufferOffset);
    // Serialize message field [score]
    bufferOffset = _serializer.uint32(obj.score, buffer, bufferOffset);
    // Serialize message field [Time]
    bufferOffset = _serializer.float32(obj.Time, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type my
    let len;
    let data = new my(null);
    // Deserialize message field [Nom]
    data.Nom = _deserializer.string(buffer, bufferOffset);
    // Deserialize message field [Prenom]
    data.Prenom = _deserializer.string(buffer, bufferOffset);
    // Deserialize message field [age]
    data.age = _deserializer.uint8(buffer, bufferOffset);
    // Deserialize message field [score]
    data.score = _deserializer.uint32(buffer, bufferOffset);
    // Deserialize message field [Time]
    data.Time = _deserializer.float32(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    let length = 0;
    length += _getByteLength(object.Nom);
    length += _getByteLength(object.Prenom);
    return length + 17;
  }

  static datatype() {
    // Returns string type for a message object
    return 'robot/my';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return '0346a09e3a60b2820776177f8ccd11f5';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    string Nom
    string Prenom
    uint8 age
    uint32 score
    float32 Time
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new my(null);
    if (msg.Nom !== undefined) {
      resolved.Nom = msg.Nom;
    }
    else {
      resolved.Nom = ''
    }

    if (msg.Prenom !== undefined) {
      resolved.Prenom = msg.Prenom;
    }
    else {
      resolved.Prenom = ''
    }

    if (msg.age !== undefined) {
      resolved.age = msg.age;
    }
    else {
      resolved.age = 0
    }

    if (msg.score !== undefined) {
      resolved.score = msg.score;
    }
    else {
      resolved.score = 0
    }

    if (msg.Time !== undefined) {
      resolved.Time = msg.Time;
    }
    else {
      resolved.Time = 0.0
    }

    return resolved;
    }
};

module.exports = my;
