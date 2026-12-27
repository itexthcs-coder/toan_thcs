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

def bt_dang16_p1_b2_c6_ds6(self):
    # Dạng 16: Sắp xếp ba phân số theo thứ tự tăng dần hoặc giảm dần
    pools = [
        [(-5, 6), (-3, 4), (-2, 3)],
        [(-7, 12), (-2, 3), (-3, 4)],
        [(3, 5), (7, 10), (8, 15)],
        [(-2, 5), (-7, 15), (-1, 3)],
        [(5, 8), (2, 3), (7, 12)],
        [(-5, 12), (1, 4), (-1, 3)]
    ]
    raw = random.choice(pools)[:]
    inc_flag = random.choice([True, False])
    sorted_raw = sorted(raw, key=lambda x: Fraction(x[0], x[1]), reverse=(not inc_flag))

    def fmt_seq(seq):
        return ';\\; '.join(['\\dfrac{%s}{%s}' % (x[0], x[1]) for x in seq])

    da = '$' + fmt_seq(sorted_raw) + '$'
    # Tao 3 hoan vi sai khac nhau
    perms = [
        [sorted_raw[1], sorted_raw[0], sorted_raw[2]],
        [sorted_raw[0], sorted_raw[2], sorted_raw[1]],
        [sorted_raw[2], sorted_raw[1], sorted_raw[0]],
        [sorted_raw[2], sorted_raw[0], sorted_raw[1]]
    ]
    distractors = []
    for pr in perms:
        s_pr = '$' + fmt_seq(pr) + '$'
        if s_pr != da and s_pr not in distractors:
            distractors.append(s_pr)
        if len(distractors) == 3:
            break

    disp_raw = raw[:]
    random.shuffle(disp_raw)
    order_word = 'từ bé đến lớn' if inc_flag else 'từ lớn đến bé'
    noidungcauhoi = ('Sắp xếp các phân số $%s$ theo thứ tự %s ta được' % (fmt_seq(disp_raw), order_word))

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    mc = 1
    for t, m in raw:
        mc = math.lcm(mc, m)
    conv = ', '.join(['$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (t, m, t * (mc // m), mc) for t, m in disp_raw])
    cmp_sym = '<' if inc_flag else '>'
    loigiai = ('Quy đồng về cùng mẫu dương $%s$: %s.\\\\Vì $%s %s %s %s %s$ nên thứ tự %s là: $%s$.' % (mc, conv, sorted_raw[0][0] * (mc // sorted_raw[0][1]), cmp_sym, sorted_raw[1][0] * (mc // sorted_raw[1][1]), cmp_sym, sorted_raw[2][0] * (mc // sorted_raw[2][1]), order_word, fmt_seq(sorted_raw)))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
