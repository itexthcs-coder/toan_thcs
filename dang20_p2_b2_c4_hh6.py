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


def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang20_p2_b2_c4_hh6(self):
    a = random.choice([30, 34, 38])
    b = a + random.choice([6, 8, 10])
    c = random.choice([25, 28, 30])
    alpha = random.choice([75, 80, 82, 85])
    cv_bac = a + b + 2 * c
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0); \\coordinate (C) at (2.8,0);\n'
        '\\coordinate (B) at (2.3,2.4); \\coordinate (A) at (0.5,2.4);\n'
        '\\draw[line width=1pt] (D)--(A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (0.167,0.8)--(2.633,0.8) (0.333,1.6)--(2.467,1.6);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một chiếc thang gỗ (như hình ảnh mục Luyện tập trang 88 trong bài học) có hai thanh trụ bên $AD$ và $BC$ đều dài bằng nhau và các thanh ngang đặt song song với nhau. Xét một khoang thang có dạng hình thang cân $ABCD$ với thanh ngang trên dài $%s\\text{ cm}$, thanh ngang dưới dài $%s\\text{ cm}$, hai đoạn trụ bên $AD = BC = %s\\text{ cm}$ và góc hợp bởi trụ bên với thanh ngang dưới là $\\widehat{D} = %s^\\circ$ (như hình minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, b, c, alpha, tikz))

    l1 = [
        '\\True Góc hợp bởi thanh trụ bên $BC$ với thanh ngang dưới là $\\widehat{C}$ cũng bằng $%s^\\circ$' % (alpha),
        'Góc $\\widehat{C}$ lớn hơn góc $\\widehat{D}$ là $10^\\circ$'
    ]
    lg1 = ('Vì khoang thang $ABCD$ là hình thang cân có đáy là hai thanh ngang nên hai góc kề đáy dưới bằng nhau: $\\widehat{C} = \\widehat{D} = %s^\\circ$.' % (alpha))

    l2 = [
        '\\True Hai thanh ngang trên và dưới song song với nhau, giúp người leo đứng vững chắc',
        'Hai thanh trụ bên $AD$ và $BC$ song song với nhau'
    ]
    lg2 = ('Trong hình thang cân $ABCD$, hai cạnh đáy (hai thanh ngang) song song với nhau; còn hai cạnh bên (hai thanh trụ) nghiêng chéo vào nhau để thang cân đối và vững chắc.')

    l3 = [
        '\\True Hai đường chéo $AC$ và $BD$ nối chéo các đầu khoang thang có độ dài bằng nhau',
        'Đoạn nối $AC$ dài hơn đoạn nối $BD$'
    ]
    lg3 = ('Theo tính chất hình thang cân, hai đường chéo $AC$ và $BD$ có độ dài bằng nhau.')

    l4 = [
        '\\True Chu vi của khung khoang thang $ABCD$ bằng $%s\\text{ cm}$' % (cv_bac),
        'Chu vi của khung khoang thang $ABCD$ bằng $%s\\text{ cm}$' % (a + b + c)
    ]
    lg4 = ('Chu vi khung khoang thang $ABCD$ là $%s + %s + %s + %s = %s\\text{ (cm)}$.' % (a, b, c, c, cv_bac))

    while True:
        a1 = random.choice(l1)
        a2 = random.choice(l2)
        a3 = random.choice(l3)
        a4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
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
