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


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang13_p2_b2_c10_hh7(self):
    k = random.randint(1, 2)
    b = 4 * k + random.randint(1, 4)
    a = b + 3 * k
    h_day = 4 * k
    c_xien = 5 * k
    h = random.randint(5, 11)
    s_day = ((a + b) * h_day) // 2
    V = s_day * h
    C = a + b + h_day + c_xien
    sxq = C * h
    tot_edges = 2 * C + 4 * h
    noidungcauhoi = ('Một hình lăng trụ đứng tứ giác có thể tích bằng $%s\\text{ cm}^3$, đáy là hình thang vuông có đáy lớn $%s\\text{ cm}$, đáy nhỏ $%s\\text{ cm}$, đường cao hình thang là $%s\\text{ cm}$ và cạnh bên còn lại dài $%s\\text{ cm}$.' % (str(V), str(a), str(b), str(h_day), str(c_xien)))
    list_1 = ['\\True Diện tích một đáy hình thang vuông bằng $%s\\text{ cm}^2$' % str(s_day), 'Diện tích một đáy hình thang vuông bằng $%s\\text{ cm}^2$' % str(s_day * 2)]
    lg_1 = 'Diện tích mặt đáy hình thang vuông là $S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ cm}^2$.' % (str(a), str(b), str(h_day), str(s_day))

    list_2 = ['\\True Chiều cao của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(h), 'Chiều cao của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(h + 4)]
    lg_2 = 'Chiều cao lăng trụ đứng là $h = \\dfrac{V}{S_{\\text{đáy}}} = \\dfrac{%s}{%s} = %s\\text{ cm}$.' % (str(V), str(s_day), str(h))

    list_3 = ['\\True Diện tích xung quanh của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str(sxq), 'Diện tích xung quanh của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str((a + b + c_xien) * h)]
    lg_3 = 'Chu vi đáy là $%s + %s + %s + %s = %s\\text{ cm}$, nên $S_{\\text{xq}} = %s \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(b), str(h_day), str(c_xien), str(C), str(C), str(h), str(sxq))

    list_4 = ['\\True Tổng độ dài $12$ cạnh của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(tot_edges), 'Tổng độ dài $12$ cạnh của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(C + 4 * h)]
    lg_4 = 'Tổng độ dài $12$ cạnh gồm $2$ chu vi đáy và $4$ cạnh bên: $2 \\cdot %s + 4 \\cdot %s = %s\\text{ cm}$.' % (str(C), str(h), str(tot_edges))
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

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
