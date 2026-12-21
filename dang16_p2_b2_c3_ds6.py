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

def bt_dang16_p2_b2_c3_ds6(self):
    t_day = -random.choice([3, 4, 5])
    drop = random.choice([4, 5, 6])
    t_night = t_day - drop
    rise = random.choice([7, 8, 9, 10])
    t_next = t_night + rise
    noidungcauhoi = "Nhiệt độ ban ngày ở đỉnh Mẫu Sơn (Lạng Sơn) vào một ngày mùa đông là $%s^\\circ\\text{C}$. Ban đêm nhiệt độ giảm thêm $%s^\\circ\\text{C}$, rồi đến trưa hôm sau lại tăng thêm $%s^\\circ\\text{C}$ so với ban đêm." % (t_day, drop, rise)
    list_nb = [
        ("\\True Giảm $%s^\\circ\\text{C}$ có thể hiểu là \"tăng $(-%s)^\\circ\\text{C}$\", nên nhiệt độ ban đêm tính bằng phép cộng $(%s) + (-%s)$" % (drop, drop, t_day, drop),
         "Ta có $(%s) + (-%s) = %s^\\circ\\text{C}$." % (t_day, drop, t_night)),
        ("Nhiệt độ ban đêm ở đỉnh Mẫu Sơn tăng lên thành $%s^\\circ\\text{C}$" % (t_day + drop),
         "Sai vì giảm thêm $%s^\\circ\\text{C}$ (lạnh hơn) nên nhiệt độ thành $%s^\\circ\\text{C}$." % (drop, t_night))
    ]
    list_th = [
        ("\\True Nhiệt độ ban đêm ở đỉnh Mẫu Sơn là $%s^\\circ\\text{C}$" % t_night,
         "Áp dụng cộng hai số nguyên âm: $(%s) + (-%s) = %s^\\circ\\text{C}$." % (t_day, drop, t_night)),
        ("So với ban ngày ($%s^\\circ\\text{C}$), nhiệt độ ban đêm ($%s^\\circ\\text{C}$) cao hơn" % (t_day, t_night),
         "Sai vì $%s < %s$ nên ban đêm lạnh hơn ban ngày." % (t_night, t_day))
    ]
    list_vd = [
        ("\\True Đến trưa hôm sau, nhiệt độ tại đỉnh Mẫu Sơn là $%s^\\circ\\text{C}$" % t_next,
         "Từ $%s^\\circ\\text{C}$ tăng thêm $%s^\\circ\\text{C}$ ta tính: $(%s) + %s = %s^\\circ\\text{C}$." % (t_night, rise, t_night, rise, t_next)),
        ("Nếu trưa hôm sau nhiệt độ chỉ tăng thêm $%s^\\circ\\text{C}$ so với ban đêm thì nhiệt độ đã vượt quá $0^\\circ\\text{C}$" % (-t_night - 1),
         "Sai vì $(%s) + %s = -1^\\circ\\text{C} < 0^\\circ\\text{C}$." % (t_night, -t_night - 1))
    ]
    list_vdc = [
        ("\\True Chênh lệch nhiệt độ giữa trưa hôm sau và ban đêm là $%s^\\circ\\text{C}$" % rise,
         "Ta có $(%s) - (%s) = (%s) + %s = %s^\\circ\\text{C}$." % (t_next, t_night, t_next, -t_night, rise)),
        ("Từ ban ngày hôm trước ($%s^\\circ\\text{C}$) đến trưa hôm sau ($%s^\\circ\\text{C}$), nhiệt độ chung cuộc đã giảm xuống" % (t_day, t_next),
         "Sai vì $%s - (%s) = %s > 0$, nhiệt độ trưa hôm sau cao hơn ban ngày hôm trước là $%s^\\circ\\text{C}$." % (t_next, t_day, t_next - t_day, t_next - t_day))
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
