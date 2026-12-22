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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang7_p2_b3_c4_hh6(self):
    a = randint(8, 16)
    h = randint(4, 9)
    b = h + randint(2, 4)
    dt = a * h
    cv_hbh = 2 * (a + b)
    cv_hcn = 2 * (a + h)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(2.6,0)--(3.4,1.6)--(0.8,1.6)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0.8,1.6)--(0.8,0);\n'
        '\\draw[line width=1pt, ->] (3.9,0.8)--(4.7,0.8);\n'
        '\\draw[line width=1pt] (5.2,0) rectangle (7.8,1.6);\n'
        '\\draw[line width=1pt] (7.0,0)--(7.0,1.6);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một hình bình hành có độ dài cạnh đáy là $%s\\text{ cm}$, cạnh bên là $%s\\text{ cm}$ và chiều cao tương ứng với cạnh đáy là $%s\\text{ cm}$. '
        'Cắt phần hình tam giác bên trái rồi ghép sang bên phải để được một hình chữ nhật (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (a, b, h, tikz)
    )

    p1 = [
        ('\\True Hình chữ nhật ghép được có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$' % (a, h),
         'Đúng. Khi cắt ghép, cạnh đáy $%s\\text{ cm}$ thành chiều dài và chiều cao $%s\\text{ cm}$ thành chiều rộng của hình chữ nhật.' % (a, h)),
        ('Hình chữ nhật ghép được có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$' % (a, b),
         'Sai. Chiều rộng hình chữ nhật bằng chiều cao $%s\\text{ cm}$ (không phải cạnh bên $%s\\text{ cm}$).' % (h, b)),
    ]
    p2 = [
        ('\\True Diện tích hình chữ nhật ghép được bằng diện tích hình bình hành ban đầu và bằng $%s\\text{ cm}^2$' % dt,
         'Đúng. Vì chỉ cắt và ghép lại các phần không chồng lấn nên diện tích hai hình bằng nhau và bằng $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, h, dt)),
        ('Diện tích hình chữ nhật ghép được lớn hơn diện tích hình bình hành ban đầu $%s\\text{ cm}^2$' % (b - h),
         'Sai. Diện tích hai hình bằng nhau và đều bằng $%s\\text{ cm}^2$.' % dt),
    ]
    p3 = [
        ('\\True Chu vi hình bình hành ban đầu là $%s\\text{ cm}$' % cv_hbh,
         'Đúng. Chu vi hình bình hành là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a, b, cv_hbh)),
        ('Chu vi hình bình hành ban đầu bằng chu vi hình chữ nhật mới và bằng $%s\\text{ cm}$' % cv_hcn,
         'Sai. Chu vi hình bình hành là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$, lớn hơn chu vi hình chữ nhật mới là $%s\\text{ cm}$.' % (a, b, cv_hbh, cv_hcn)),
    ]
    p4 = [
        ('\\True Chu vi hình bình hành ban đầu lớn hơn chu vi hình chữ nhật mới là $%s\\text{ cm}$' % (cv_hbh - cv_hcn),
         'Đúng. Hiệu hai chu vi là $%s - %s = %s\\text{ (cm)}$.' % (cv_hbh, cv_hcn, cv_hbh - cv_hcn)),
        ('Chu vi hình chữ nhật mới lớn hơn chu vi hình bình hành ban đầu là $%s\\text{ cm}$' % (cv_hbh - cv_hcn),
         'Sai. Vì cạnh bên $%s\\text{ cm} > %s\\text{ cm}$ nên chu vi hình bình hành lớn hơn chu vi hình chữ nhật.' % (b, h)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
