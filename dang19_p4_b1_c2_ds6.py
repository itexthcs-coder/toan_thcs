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

def bt_dang19_p4_b1_c2_ds6(self):
    s = random.choice([3, 4, 5])
    a_len = s * random.randint(4, 7)
    b_len = s * random.randint(2, 4)
    total_sq = (a_len // s) * (b_len // s)
    bad_s = s + 1 if (a_len % (s + 1) != 0 or b_len % (s + 1) != 0) else s + 2
    while a_len % bad_s == 0 and b_len % bad_s == 0:
        bad_s += 1

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (4.8,0);\n"
        "\\coordinate (C) at (4.8,2.4);\n"
        "\\coordinate (D) at (0,2.4);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n"
        "\\draw[line width=1pt, dashed] (1.2,0)--(1.2,2.4) (2.4,0)--(2.4,2.4) (3.6,0)--(3.6,2.4);\n"
        "\\draw[line width=1pt, dashed] (0,1.2)--(4.8,1.2);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below right] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (D) circle (1pt) node[above left] {$D$};\n"
        "\\node[below] at (2.4,0) {$%s$ m};\n"
        "\\node[left] at (0,1.2) {$%s$ m};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (a_len, b_len)

    noidungcauhoi = (
        "Một mảnh vườn hình chữ nhật $ABCD$ có chiều dài $%s$ m và chiều rộng $%s$ m như hình vẽ:\n%s\n"
        "Người ta muốn chia mảnh vườn này thành các ô vuông nhỏ bằng nhau để trồng hoa (không thừa phần đất nào).\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hỏi có thể chia mảnh vườn thành các ô vuông có cạnh $%s$ m được không? Nếu được thì chia thành tất cả bao nhiêu ô vuông?\n"
        "\\item Có thể chia mảnh vườn thành các ô vuông có cạnh $%s$ m được không? Vì sao?\n"
        "\\end{enumEX}"
        % (a_len, b_len, tikz, s, bad_s)
    )
    bad_reason = "$%s \\not\\vdots %s$" % (a_len, bad_s) if a_len % bad_s != 0 else "$%s \\not\\vdots %s$" % (b_len, bad_s)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Để chia đều được theo cả hai chiều, độ dài cạnh ô vuông phải là ước của cả $%s$ và $%s$.\\\\\n"
        "Vì $%s : %s = %s$ và $%s : %s = %s$ nên có thể chia đều thành các ô vuông cạnh $%s$ m.\\\\\n"
        "Số ô vuông chia được là: $%s \\cdot %s = %s$ (ô vuông).\n"
        "\\item Không thể chia thành các ô vuông cạnh $%s$ m vì %s (không chia đều được theo chiều cạnh đó).\n"
        "\\end{enumEX}"
        % (a_len, b_len, a_len, s, a_len // s, b_len, s, b_len // s, s, a_len // s, b_len // s, total_sq, bad_s, bad_reason)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
