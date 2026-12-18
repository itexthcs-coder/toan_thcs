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

def bt_dang19_p2_b5_c9_hh7(self):
    m = random.randint(4, 10)
    h = random.randint(m + 2, m + 10)
    a = random.randint(m + 3, m + 12)
    bc = 2 * m
    S = h * m
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.4,0);\n'
        '\\coordinate (I) at (2.7,0);\n'
        '\\coordinate (A) at (2.7,4.2);\n'
        '\\coordinate (J) at (3.9,2.33);\n'
        '\\coordinate (H) at (2.7,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(I);\n'
        '\\draw[line width=1pt, dashed] (B)--(J);\n'
        '\\draw[line width=0.8pt] (I) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[below] {$I$};\n'
        '\\fill (J) circle (1pt) node[above right] {$J$};\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một khung biển quảng cáo nhọn có dạng $\\Delta ABC$ cân tại $A$ với cạnh đáy $BC = %s\\text{ dm}$. Thanh giằng thẳng đứng $AI \\perp BC$ ($I \\in BC$) dài $%s\\text{ dm}$ và thanh chống phụ $BJ \\perp AC$ ($J \\in AC$) cắt $AI$ tại điểm $H$ (như hình vẽ).\n%s' % (str(bc), str(h), tikz_code))
    list_1 = ['\\True Điểm $I$ là trung điểm của cạnh $BC$ và $IB = IC = %s\\text{ dm}$' % str(m), 'Điểm $I$ chia $BC$ theo tỉ số $IB = 2IC$']
    lg_1 = 'Vì $\\Delta ABC$ cân tại $A$ và $AI \\perp BC$ nên $\\Delta AIB = \\Delta AIC$ (cạnh huyền -- cạnh góc vuông), suy ra $IB = IC = \\dfrac{%s}{2} = %s\\text{ dm}$.' % (str(bc), str(m))

    list_2 = ['\\True Thanh giằng $AI$ là đường trung trực của $BC$ và chứa giao điểm ba đường trung trực của $\\Delta ABC$', 'Điểm $H$ luôn là trung điểm của thanh giằng $AI$']
    lg_2 = 'Vì $AI \\perp BC$ tại trung điểm $I$ nên $AI$ là đường trung trực của $BC$, do đó giao điểm ba đường trung trực của $\\Delta ABC$ nằm trên $AI$.'

    list_3 = ['\\True Điểm $H$ là trực tâm nên thanh cao thứ ba hạ từ $C$ xuống $AB$ cũng đi qua $H$', 'Đường cao hạ từ $C$ xuống $AB$ cắt $AI$ tại một điểm khác $H$']
    lg_3 = 'Hai đường cao $AI$ và $BJ$ cắt nhau tại $H$ nên $H$ là trực tâm $\\Delta ABC$, do đó đường cao hạ từ $C$ cũng đi qua $H$.'

    list_4 = ['\\True Diện tích khung biển quảng cáo bằng $%s\\text{ dm}^2$' % str(S), 'Diện tích khung biển quảng cáo bằng $%s\\text{ dm}^2$' % str(2 * S)]
    lg_4 = 'Diện tích khung biển $\\Delta ABC$ là $S = \\dfrac{1}{2} AI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.' % (str(h), str(bc), str(S))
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
