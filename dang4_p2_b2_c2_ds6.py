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

def bt_dang4_p2_b2_c2_ds6(self):
    a1 = random.randint(140, 250) * 10 + random.choice([2, 4, 6, 8])
    b1 = random.randint(110, 190) * 10 + 5
    a2 = random.randint(160, 280) * 10 + random.choice([4, 6, 8])
    b2 = random.randint(110, 150) * 10
    sa1, sb1 = fmt_int_space(a1), fmt_int_space(b1)
    sa2, sb2 = fmt_int_space(a2), fmt_int_space(b2)

    noidungcauhoi = "Không thực hiện phép tính, xét hai biểu thức $A = %s + %s$ và $B = %s - %s$." % (sa1, sb1, sa2, sb2)
    list_nb = [
        ("\\True Biểu thức $A$ không chia hết cho $2$",
         "Số $%s$ tận cùng là $%s$ (chia hết cho $2$), còn $%s$ tận cùng là $5$ (không chia hết cho $2$) nên $A \\not\\vdots 2$." % (sa1, a1 % 10, sb1)),
        ("Biểu thức $A$ chia hết cho $2$",
         "Sai vì $%s \\vdots 2$ nhưng $%s \\not\\vdots 2$ nên $A \\not\\vdots 2$." % (sa1, sb1))
    ]
    list_th = [
        ("\\True Biểu thức $B$ chia hết cho $2$",
         "Số $%s$ tận cùng là $%s$ và $%s$ tận cùng là $0$ (đều chia hết cho $2$) nên $B \\vdots 2$." % (sa2, a2 % 10, sb2)),
        ("Biểu thức $B$ chia hết cho $5$",
         "Sai vì $%s$ tận cùng là $0$ ($\\vdots 5$), còn $%s$ tận cùng là $%s$ ($\\not\\vdots 5$) nên $B \\not\\vdots 5$." % (sb2, sa2, a2 % 10))
    ]
    list_vd = [
        ("\\True Biểu thức $A$ không chia hết cho $5$",
         "Vì $%s$ tận cùng là $5$ ($\\vdots 5$) nhưng $%s$ tận cùng là $%s$ ($\\not\\vdots 5$) nên $A \\not\\vdots 5$." % (sb1, sa1, a1 % 10)),
        ("Biểu thức $A$ chia hết cho cả $2$ và $5$",
         "Sai vì $A$ tận cùng bằng $%s$ nên không chia hết cho cả $2$ và $5$." % ((a1 + b1) % 10))
    ]
    list_vdc = [
        ("\\True Tổng $A + B$ không chia hết cho $2$",
         "Vì $B \\vdots 2$ còn $A \\not\\vdots 2$ nên $(A + B) \\not\\vdots 2$." ),
        ("Hiệu $A - B$ chia hết cho $5$" if (a1 + b1 - (a2 - b2)) % 5 != 0 else "Hiệu $A - B$ chia hết cho $2$",
         "Ta có $B \\vdots 2$ và $A \\not\\vdots 2$ nên hiệu $(A - B) \\not\\vdots 2$; đồng thời kiểm tra tận cùng của $A - B$ cho thấy không chia hết." if (a1 + b1 - (a2 - b2)) % 5 == 0 else "Sai vì $A - B$ có chữ số tận cùng là $%s \\not\\vdots 5$." % ((a1 + b1 - (a2 - b2)) % 10))
    ]
    # Make list_vdc false option unconditionally clean:
    list_vdc[1] = (
        "Tổng $A + B$ chia hết cho $2$",
        "Sai vì $B \\vdots 2$ và $A \\not\\vdots 2$ nên $(A + B) \\not\\vdots 2$."
    )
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
