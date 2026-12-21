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

def bt_dang17_p2_b1_c2_ds6(self):
    packs = random.randint(10, 18)
    while packs % 5 == 0:
        packs += 1
    each = 5 * random.randint(5, 9)
    groups = 5
    extra_packs = 3
    extra_each = 5 * random.randint(2, 4)

    noidungcauhoi = (
        "Nhân dịp sinh nhật, mẹ mua cho Minh $%s$ gói kẹo giống nhau, mỗi gói có $%s$ chiếc kẹo. "
        "Lớp của Minh được chia đều thành $%s$ tổ."
        % (packs, each, groups)
    )
    list_nb = [
        ("\\True Số kẹo trong mỗi gói ($%s$ chiếc) chia hết cho $%s$" % (each, groups),
         "Ta có $%s = %s \\cdot %s$ nên $%s \\vdots %s$." % (each, each // groups, groups, each, groups)),
        ("Số gói kẹo ($%s$ gói) chia hết cho $%s$" % (packs, groups),
         "Sai vì $%s$ chia $%s$ dư $%s \\neq 0$." % (packs, groups, packs % groups))
    ]
    list_th = [
        ("\\True Không cần tính tích, có thể khẳng định tổng số kẹo $%s \\cdot %s$ chia hết cho $%s$" % (packs, each, groups),
         "Trong tích $%s \\cdot %s$ có thừa số $%s \\vdots %s$ nên cả tích chia hết cho $%s$, tức Minh chia đều được kẹo cho $%s$ tổ." % (packs, each, each, groups, groups, groups)),
        ("Minh không thể chia đều số kẹo cho $%s$ tổ vì $%s \\not\\vdots %s$" % (groups, packs, groups),
         "Sai vì trong một tích chỉ cần một thừa số chia hết cho $%s$ thì tích chia hết cho $%s$." % (groups, groups))
    ]
    list_vd = [
        ("\\True Mỗi tổ sẽ nhận được đúng $%s$ chiếc kẹo" % (packs * (each // groups)),
         "Mỗi gói chia cho $%s$ tổ được $%s : %s = %s$ chiếc; với $%s$ gói thì mỗi tổ nhận $%s \\cdot %s = %s$ chiếc." % (groups, each, groups, each // groups, packs, packs, each // groups, packs * (each // groups))),
        ("Mỗi tổ nhận được $%s$ chiếc kẹo" % (packs * (each // groups) + 5),
         "Sai vì $(%s \\cdot %s) : %s = %s \\cdot %s = %s$ chiếc." % (packs, each, groups, packs, each // groups, packs * (each // groups)))
    ]
    list_vdc = [
        ("\\True Nếu Minh có thêm $%s$ hộp bánh, mỗi hộp $%s$ chiếc thì tổng số kẹo và bánh vẫn chia đều được cho $%s$ tổ" % (extra_packs, extra_each, groups),
         "Vì $%s \\vdots %s$ nên $(%s \\cdot %s) \\vdots %s$; kết hợp $(%s \\cdot %s) \\vdots %s$ nên tổng chia hết cho $%s$." % (extra_each, groups, extra_packs, extra_each, groups, packs, each, groups, groups)),
        ("Nếu bớt đi $1$ chiếc kẹo để Minh ăn trước thì số kẹo còn lại vẫn chia đều được cho $%s$ tổ" % (groups),
         "Sai vì $(%s \\cdot %s) \\vdots %s$ nhưng $1 \\not\\vdots %s$ nên hiệu không chia hết cho $%s$." % (packs, each, groups, groups, groups))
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
