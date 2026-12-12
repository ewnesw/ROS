
(cl:in-package :asdf)

(defsystem "robot-srv"
  :depends-on (:roslisp-msg-protocol :roslisp-utils )
  :components ((:file "_package")
    (:file "my" :depends-on ("_package_my"))
    (:file "_package_my" :depends-on ("_package"))
  ))