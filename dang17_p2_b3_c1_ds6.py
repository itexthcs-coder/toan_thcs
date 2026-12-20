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

def bt_dang17_p2_b3_c1_ds6(self):
    # Chiều cao 3 bạn (cm): ví dụ Cường thấp nhất, An ở giữa, Bắc cao nhất (148, 150, 153) hoặc biến thể
    h_cuong = random.randint(145, 149)
    h_an = h_cuong + random.randint(2, 4)
    h_bac = h_an + random.randint(2, 4)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1.2pt] (0,0)--(0,3.2);\n'
        '\\draw[line width=1pt] (-0.5,0)--(0.5,0);\n'
        '\\coordinate (A) at (0,0.8);\n'
        '\\coordinate (B) at (0,1.6);\n'
        '\\coordinate (C) at (0,2.4);\n'
        '\\fill (A) circle (1.8pt) node[right] {$A$};\n'
        '\\fill (B) circle (1.8pt) node[right] {$B$};\n'
        '\\fill (C) circle (1.8pt) node[right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        """Ba bạn An, Bắc, Cường dựng cố định một cây sào thẳng đứng trên mặt đất rồi đánh dấu chiều cao của mỗi bạn lên đó bởi ba điểm (tính từ mặt đất lên). Bạn Cường đặt tên cho các điểm theo thứ tự từ dưới lên trên là $A, B, C$ (như hình vẽ) và giải thích: ``$A$ ứng với chiều cao bạn An, $B$ ứng với chiều cao bạn Bắc, $C$ ứng với chiều cao bạn Cường\'\'. Biết An cao $%s\\text{ cm}$, Bắc cao $%s\\text{ cm}$ và Cường cao $%s\\text{ cm}$.
%s"""
        % (str(h_an), str(h_bac), str(h_cuong), tikz)
    )

    list_nb_da_1 = [
        '\\True Thứ tự chiều cao của ba bạn từ thấp đến cao là: Cường ($%s\\text{ cm}$), An ($%s\\text{ cm}$), Bắc ($%s\\text{ cm}$)' % (h_cuong, h_an, h_bac),
        'Bạn Cường cao hơn bạn An',
    ]
    loigiai_nb_1 = ('So sánh ba chiều cao: $%s < %s < %s$, nên thứ tự từ thấp đến cao là Cường, An, Bắc.' % (h_cuong, h_an, h_bac))

    list_th_da_1 = [
        '\\True Giải thích của bạn Cường là sai vì các điểm từ dưới lên phải ứng với chiều cao tăng dần',
        'Giải thích của bạn Cường là hoàn toàn chính xác',
    ]
    loigiai_th_1 = ('Theo thứ tự từ dưới lên trên của cây sào, điểm thấp hơn ứng với chiều cao nhỏ hơn; Cường gán $A$ (thấp nhất) cho An là sai.')

    list_vd_da_1 = [
        '\\True Sửa lại cho đúng thì điểm $A$ ứng với bạn Cường, điểm $B$ ứng với bạn An và điểm $C$ ứng với bạn Bắc',
        'Sửa lại cho đúng thì điểm $B$ ứng với bạn Bắc và điểm $C$ ứng với bạn An',
    ]
    loigiai_vd_1 = ('Vì $%s < %s < %s$ nên từ dưới lên trên: điểm $A$ (thấp nhất) ứng với Cường, điểm $B$ (ở giữa) ứng với An, điểm $C$ (cao nhất) ứng với Bắc.' % (h_cuong, h_an, h_bac))

    diff_cb = h_bac - h_cuong
    list_vdc_da_1 = [
        '\\True Khoảng cách trên cây sào từ điểm $A$ đến điểm $C$ bằng $%s\\text{ cm}$' % diff_cb,
        'Điểm $B$ nằm chính giữa hai điểm $A$ và $C$ chỉ khi chiều cao của Bắc và Cường chênh nhau $1\\text{ cm}$',
    ]
    loigiai_vdc_1 = ('Khoảng cách từ điểm $A$ ($%s\\text{ cm}$) đến điểm $C$ ($%s\\text{ cm}$) là $%s - %s = %s\\text{ cm}$.' % (h_cuong, h_bac, h_bac, h_cuong, diff_cb))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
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
