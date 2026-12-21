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

def bt_dang4_p2_b1_c3_ds6(self):
    start = random.choice([-4, -3, -2, 2, 3])
    s1 = random.randint(4, 8)
    s2 = random.randint(2, 6)
    while s1 == s2:
        s2 = random.randint(2, 6)
    after1 = start + s1
    final = after1 - s2
    total_dist = s1 + s2
    noidungcauhoi = "Trên trục số nằm ngang, một điểm xuất phát từ vị trí $%s$, trước tiên di chuyển $%s$ đơn vị theo chiều dương, sau đó di chuyển tiếp $%s$ đơn vị theo chiều âm." % (start, s1, s2)
    list_nb = [
        ("\\True Sau bước di chuyển thứ nhất theo chiều dương, điểm đó đến vị trí số $%s$" % after1,
         "Từ điểm $%s$ đi $%s$ đơn vị sang phải (chiều dương) sẽ đến điểm $%s$." % (start, s1, after1)),
        ("Điểm xuất phát $%s$ nằm cùng phía với điểm $%s$ so với gốc $O$ nếu chúng trái dấu" % (start, after1),
         "Sai: điểm $%s$ ở %s gốc $O$, còn sau bước 1 điểm $%s$ ở bên phải gốc $O$." % (start, "bên trái" if start < 0 else "bên phải", after1)) if start < 0 else (
             "Sau bước 1 theo chiều dương, vị trí mới nằm bên trái điểm $%s$" % start,
             "Sai vì đi theo chiều dương là đi sang phải nên vị trí mới lớn hơn $%s$." % start
         )
    ]
    list_th = [
        ("\\True Vị trí cuối cùng sau hai bước di chuyển là điểm $%s$" % final,
         "Từ điểm $%s$ đi ngược lại $%s$ đơn vị theo chiều âm (sang trái) ta đến điểm $%s$." % (after1, s2, final)),
        ("Vị trí cuối cùng nằm bên trái điểm xuất phát ban đầu" if final > start else "Vị trí cuối cùng nằm bên phải điểm xuất phát ban đầu",
         "Sai vì điểm cuối cùng là $%s$, so với điểm xuất phát $%s$ thì $%s %s %s$." % (final, start, final, ">" if final > start else "<", start))
    ]
    list_vd = [
        ("\\True Tổng quãng đường điểm đó đã đi qua trong cả hai bước là $%s$ đơn vị" % total_dist,
         "Bước 1 đi $%s$ đơn vị, bước 2 đi $%s$ đơn vị nên tổng quãng đường là $%s + %s = %s$ đơn vị." % (s1, s2, s1, s2, total_dist)),
        ("Khoảng cách giữa vị trí cuối cùng và vị trí xuất phát ban đầu bằng $%s$ đơn vị" % (total_dist),
         "Sai vì vị trí đầu là $%s$ và vị trí cuối là $%s$, chỉ cách nhau $|%s - %s|$ bằng $%s$ đơn vị." % (start, final, final, start, abs(final - start)))
    ]
    list_vdc = [
        ("\\True Nếu đổi thứ tự: từ $%s$ đi $%s$ đơn vị theo chiều âm trước rồi mới đi $%s$ đơn vị theo chiều dương, ta vẫn kết thúc tại điểm $%s$" % (start, s2, s1, final),
         "Từ $%s$ sang trái $%s$ đơn vị đến $%s$, rồi sang phải $%s$ đơn vị đến $%s$, kết quả không đổi." % (start, s2, start - s2, s1, final)),
        ("Vị trí cuối cùng $%s$ luôn cách gốc $O$ một khoảng bằng $%s$ đơn vị" % (final, abs(final) + 2),
         "Sai vì điểm $%s$ cách gốc $O$ đúng $%s$ đơn vị." % (final, abs(final)))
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
