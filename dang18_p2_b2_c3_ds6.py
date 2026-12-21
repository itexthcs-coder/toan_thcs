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

def bt_dang18_p2_b2_c3_ds6(self):
    t_air = -random.choice([42, 48, 52])
    t_gnd = random.choice([24, 27, 31])
    diff = t_gnd - t_air
    t_mid = -random.choice([12, 15, 18])
    noidungcauhoi = "Nhiệt độ bên ngoài của một máy bay khi bay ở độ cao $10\\,000\\text{ m}$ là $%s^\\circ\\text{C}$. Khi hạ cánh xuống đường băng sân bay, nhiệt độ đo được tại mặt đất là $%s^\\circ\\text{C}$. (Giả sử khi bay qua độ cao $5\\,000\\text{ m}$, nhiệt độ là $%s^\\circ\\text{C}$)." % (t_air, t_gnd, t_mid)
    list_nb = [
        ("\\True Để tính độ chênh lệch nhiệt độ giữa mặt đất và độ cao $10\\,000\\text{ m}$, ta thực hiện phép trừ $%s - (%s)$" % (t_gnd, t_air),
         "Chênh lệch nhiệt độ (nhiệt độ cao trừ nhiệt độ thấp) là $%s - (%s)$." % (t_gnd, t_air)),
        ("Hiệu $%s - (%s)$ bằng $%s^\\circ\\text{C}$" % (t_gnd, t_air, t_gnd + t_air),
         "Sai vì $%s - (%s) = %s + %s = %s^\\circ\\text{C}$." % (t_gnd, t_air, t_gnd, -t_air, diff))
    ]
    list_th = [
        ("\\True Độ chênh lệch nhiệt độ giữa lúc hạ cánh và lúc bay ở độ cao $10\\,000\\text{ m}$ là $%s^\\circ\\text{C}$" % diff,
         "Ta có $%s - (%s) = %s + %s = %s^\\circ\\text{C}$." % (t_gnd, t_air, t_gnd, -t_air, diff)),
        ("Khi hạ cánh từ $10\\,000\\text{ m}$ xuống $5\\,000\\text{ m}$, nhiệt độ giảm đi $%s^\\circ\\text{C}$" % (t_mid - t_air),
         "Sai vì nhiệt độ tăng từ $%s^\\circ\\text{C}$ lên $%s^\\circ\\text{C}$ (tăng thêm $%s^\\circ\\text{C}$)." % (t_air, t_mid, t_mid - t_air))
    ]
    list_vd = [
        ("\\True Từ độ cao $5\\,000\\text{ m}$ xuống mặt đất, nhiệt độ tăng thêm $%s^\\circ\\text{C}$" % (t_gnd - t_mid),
         "Ta có $%s - (%s) = %s + %s = %s^\\circ\\text{C}$." % (t_gnd, t_mid, t_gnd, -t_mid, t_gnd - t_mid)),
        ("Tổng của hai mức nhiệt độ ở độ cao $10\\,000\\text{ m}$ và mặt đất là một số dương" % (),
         "Sai vì $(%s) + %s = %s < 0$." % (t_air, t_gnd, t_air + t_gnd))
    ]
    list_vdc = [
        ("\\True Hiệu $(%s) - %s$ cho kết quả là $-%s^\\circ\\text{C}$, là số đối của độ chênh lệch nhiệt độ" % (t_air, t_gnd, diff),
         "Ta có $(%s) - %s = -(%s + %s) = -%s$." % (t_air, t_gnd, -t_air, t_gnd, diff)),
        ("Trung bình cộng nhiệt độ (nếu lấy tổng chia $2$) tại $10\\,000\\text{ m}$ và $5\\,000\\text{ m}$ bằng $%s^\\circ\\text{C}$" % ((t_air + t_mid) // 2 + 5),
         "Sai vì tổng hai nhiệt độ này là $(%s) + (%s) = %s$, chia $2$ không ra $%s$." % (t_air, t_mid, t_air + t_mid, (t_air + t_mid) // 2 + 5))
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
