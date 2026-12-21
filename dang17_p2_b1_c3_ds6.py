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

def bt_dang17_p2_b1_c3_ds6(self):
    peak = random.choice([3143, 2850, 3420])
    vinh = -random.choice([30, 45, 65])
    tau = -random.choice([120, 180, 250])
    trench = -random.choice([10971, 10850])
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (0,-2.4)--(0,2.4);\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(2.5,0);\n"
        "\\fill (0,0) circle (1.5pt) node[right=4pt] {$0\\text{ m}$ (Mực nước biển)};\n"
        "\\fill (0,1.6) circle (1.8pt) node[left=4pt] {Đỉnh núi};\n"
        "\\fill (0,-0.9) circle (1.8pt) node[left=4pt] {Đáy vịnh};\n"
        "\\fill (0,-1.8) circle (1.8pt) node[left=4pt] {Tàu ngầm};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = "Quy ước độ cao của mực nước biển là $0\\text{ m}$. Cho biết một đỉnh núi cao $%s\\text{ m}$ (trên mực nước biển), đáy vịnh có độ cao $%s\\text{ m}$, một tàu ngầm đang lặn ở độ cao $%s\\text{ m}$ và một rãnh biển sâu $%s\\text{ m}$ dưới mực nước biển.\n" % (fmt_int_space(peak), vinh, tau, fmt_int_space(-trench)) + tikz
    list_nb = [
        ("\\True Độ cao của rãnh biển so với mực nước biển được viết bằng số nguyên âm là $%s\\text{ m}$" % fmt_int_space(trench),
         "Độ sâu $%s\\text{ m}$ dưới mực nước biển biểu diễn bằng số nguyên âm là $%s\\text{ m}$." % (fmt_int_space(-trench), fmt_int_space(trench))),
        ("Độ cao $%s\\text{ m}$ của tàu ngầm nghĩa là tàu ngầm đang ở trên mực nước biển $%s\\text{ m}$" % (tau, -tau),
         "Sai vì dấu âm biểu thị ở dưới mực nước biển, tức tàu ngầm sâu $%s\\text{ m}$ dưới mực nước biển." % (-tau))
    ]
    list_th = [
        ("\\True Trong ba vị trí dưới mặt nước, đáy vịnh là nơi nằm gần mặt nước biển nhất" % (),
         "So sánh độ sâu: $%s < %s < %s$ nên $%s > %s > %s$, vị trí đáy vịnh ($%s\\text{ m}$) cao nhất và gần mặt biển ($0\\text{ m}$) nhất." % (-vinh, -tau, -trench, vinh, tau, fmt_int_space(trench), vinh)),
        ("Rãnh biển có độ cao lớn hơn độ cao của tàu ngầm vì $%s > %s$" % (fmt_int_space(-trench), -tau),
         "Sai vì ở độ cao âm ta có $%s < %s$, rãnh biển nằm sâu hơn tàu ngầm rất nhiều." % (fmt_int_space(trench), tau))
    ]
    list_vd = [
        ("\\True Khoảng cách theo phương thẳng đứng giữa tàu ngầm và đáy vịnh là $%s\\text{ m}$" % (-tau + vinh),
         "Tàu ngầm sâu $%s\\text{ m}$, đáy vịnh sâu $%s\\text{ m}$, cách nhau $%s - %s = %s\\text{ m}$." % (-tau, -vinh, -tau, -vinh, -tau + vinh)),
        ("Khoảng cách thẳng đứng từ đỉnh núi đến đáy vịnh là $%s\\text{ m}$" % (peak + vinh),
         "Sai vì đỉnh núi cao trên mặt biển $%s\\text{ m}$ và đáy vịnh sâu dưới mặt biển $%s\\text{ m}$, cách nhau $%s + %s = %s\\text{ m}$." % (fmt_int_space(peak), -vinh, fmt_int_space(peak), -vinh, fmt_int_space(peak - vinh)))
    ]
    list_vdc = [
        ("\\True Nếu tàu ngầm lặn xuống sâu thêm $50\\text{ m}$ nữa thì độ cao mới của tàu ngầm là $%s\\text{ m}$" % (tau - 50),
         "Lặn sâu thêm $50\\text{ m}$ là đi theo chiều âm $50$ đơn vị, độ sâu thành $%s\\text{ m}$, viết là $%s\\text{ m}$." % (-tau + 50, tau - 50)),
        ("Thứ tự độ cao tăng dần của bốn vị trí là: đỉnh núi; đáy vịnh; tàu ngầm; rãnh biển" % (),
         "Sai vì đó là thứ tự giảm dần; tăng dần phải là: rãnh biển; tàu ngầm; đáy vịnh; đỉnh núi.")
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
