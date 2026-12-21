import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang18_p2_b1_c2_ds6(self):
    total_stu = random.choice([36, 40, 48])
    divs = [d for d in range(2, total_stu + 1) if total_stu % d == 0]
    bad_g = [g for g in range(5, 11) if total_stu % g != 0][0]
    good_g1, good_g2 = 4, 6 if total_stu in (36, 48) else 8

    noidungcauhoi = "Cô giáo muốn chia đều $%s$ học sinh thành các nhóm có số người như nhau để thực hiện các dự án học tập." % (total_stu)
    list_nb = [
        ("\\True Nếu chia thành $%s$ nhóm thì mỗi nhóm có đúng $%s$ học sinh" % (good_g1, total_stu // good_g1),
         "Vì $%s : %s = %s$ (chia hết) nên chia $%s$ nhóm được mỗi nhóm $%s$ học sinh." % (total_stu, good_g1, total_stu // good_g1, good_g1, total_stu // good_g1)),
        ("Có thể chia đều $%s$ học sinh thành $%s$ nhóm" % (total_stu, bad_g),
         "Sai vì $%s \\not\\vdots %s$ nên không thể chia đều thành $%s$ nhóm." % (total_stu, bad_g, bad_g))
    ]
    list_th = [
        ("\\True Có thể chia đều $%s$ học sinh thành $%s$ nhóm, khi đó mỗi nhóm có $%s$ học sinh" % (total_stu, good_g2, total_stu // good_g2),
         "Vì $%s : %s = %s$ nên chia đều được thành $%s$ nhóm, mỗi nhóm $%s$ học sinh." % (total_stu, good_g2, total_stu // good_g2, good_g2, total_stu // good_g2)),
        ("Số lượng học sinh ở mỗi nhóm không phải là ước của $%s$" % (total_stu),
         "Sai vì $%s$ chia hết cho số người mỗi nhóm nên số người mỗi nhóm phải là ước của $%s$." % (total_stu, total_stu))
    ]
    per_stu = 4
    list_vd = [
        ("\\True Nếu yêu cầu mỗi nhóm có $%s$ học sinh thì cần chia thành $%s$ nhóm" % (per_stu, total_stu // per_stu),
         "Số nhóm là $%s : %s = %s$ (nhóm)." % (total_stu, per_stu, total_stu // per_stu)),
        ("Nếu mỗi nhóm có $%s$ học sinh thì cần chia thành $%s$ nhóm" % (per_stu, total_stu // per_stu + 2),
         "Sai vì $%s : %s = %s$ nhóm." % (total_stu, per_stu, total_stu // per_stu))
    ]
    list_vdc = [
        ("\\True Nếu lớp có thêm $%s$ học sinh chuyển đến nữa thì vẫn chia đều được thành $%s$ nhóm" % (good_g1, good_g1),
         "Vì $%s \\vdots %s$ và $%s \\vdots %s$ nên $(%s + %s) \\vdots %s$." % (total_stu, good_g1, good_g1, good_g1, total_stu, good_g1, good_g1)),
        ("Tổng số cách chia thành các nhóm có từ $2$ học sinh trở lên (và có ít nhất $2$ nhóm) là $%s$" % (len(divs)),
         "Sai vì $\\text{Ư}(%s)$ gồm cả $1$ và $%s$; số cách chia phải bỏ $1$ và $%s$ (nếu đòi hỏi ít nhất $2$ nhóm và mỗi nhóm $\\ge 2$ người)." % (total_stu, total_stu, total_stu))
    ]
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
