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
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang15_p2_b1_c3_ds6(self):
    d1 = random.randint(8, 16)
    d2 = random.randint(d1 + 2, d1 + 7)
    noidungcauhoi = "Trên một sợi dây dài coi như một trục số nằm ngang (chiều dương từ trái sang phải), một điểm $M$ đi được $%s$ đơn vị theo chiều dương (ta nói $M$ di chuyển $+%s$ đơn vị) và một điểm $N$ đi được $%s$ đơn vị theo chiều âm (ta nói $N$ di chuyển $-%s$ đơn vị), cả hai cùng xuất phát từ gốc $O$." % (d1, d1, d2, d2)
    list_nb = [
        ("\\True Sau khi di chuyển, điểm $M$ dừng ở số $%s$ và điểm $N$ dừng ở số $-%s$" % (d1, d2),
         "Xuất phát từ $O$ đi $%s$ đơn vị theo chiều dương đến $%s$; đi $%s$ đơn vị theo chiều âm đến $-%s$." % (d1, d1, d2, d2)),
        ("Vì $%s > -%s$ nên quãng đường điểm $M$ đi được dài hơn quãng đường điểm $N$ đi được" % (d1, d2),
         "Sai vì quãng đường của $M$ là $%s$ đơn vị, còn quãng đường của $N$ là $%s$ đơn vị, mà $%s < %s$." % (d1, d2, d1, d2))
    ]
    list_th = [
        ("\\True Số nguyên biểu diễn vị trí cuối cùng của $N$ nhỏ hơn của $M$ ($-%s < %s$)" % (d2, d1),
         "Mọi số nguyên âm đều nhỏ hơn số nguyên dương nên $-%s < %s$." % (d2, d1)),
        ("Khoảng cách từ điểm $N$ đến gốc $O$ bằng $-%s$ đơn vị" % d2,
         "Sai vì khoảng cách luôn là số dương, điểm $N$ cách gốc $O$ đúng $%s$ đơn vị." % d2)
    ]
    list_vd = [
        ("\\True Quãng đường điểm $N$ đã đi nhiều hơn quãng đường điểm $M$ đã đi là $%s$ đơn vị" % (d2 - d1),
         "Hiệu hai quãng đường là $%s - %s = %s$ đơn vị." % (d2, d1, d2 - d1)),
        ("Khoảng cách giữa vị trí cuối cùng của $M$ và $N$ là $%s$ đơn vị" % (d2 - d1),
         "Sai vì $M$ và $N$ ở hai phía khác nhau của gốc $O$ nên khoảng cách giữa chúng là $%s + %s = %s$ đơn vị." % (d1, d2, d1 + d2))
    ]
    list_vdc = [
        ("\\True Sau khi dừng lại, điểm $N$ nằm xa gốc $O$ hơn điểm $M$" % (),
         "$N$ cách gốc $O$ $%s$ đơn vị, còn $M$ cách gốc $O$ $%s$ đơn vị ($%s > %s$)." % (d2, d1, d2, d1)),
        ("Để hai điểm gặp nhau tại gốc $O$ trở lại, cả $M$ và $N$ đều cần đi thêm $%s$ đơn vị" % d1,
         "Sai vì $M$ cần đi ngược lại $%s$ đơn vị, còn $N$ cần đi ngược lại $%s$ đơn vị." % (d1, d2))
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
