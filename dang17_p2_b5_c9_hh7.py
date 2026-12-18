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

def bt_dang17_p2_b5_c9_hh7(self):
    R = random.randint(10, 25)
    ac = 2 * R
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (3,0.4);\n'
        '\\coordinate (A) at (0.6,1.6);\n'
        '\\coordinate (B) at (2.8,2.9);\n'
        '\\coordinate (C) at (5.3,1.8);\n'
        '\\draw[line width=1pt] (0.3,1.1) arc (160:22:2.85);\n'
        '\\draw[line width=1pt] (A)--(B)--(C);\n'
        '\\draw[line width=1pt, dashed] (O)--(A) (O)--(B) (O)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một mảnh vành chi tiết máy hình tròn bị gãy chỉ còn lại một phần cung viền ngoài (như hình vẽ). Kỹ sư chọn ba điểm phân biệt $A, B, C$ trên đường viền cung tròn để khôi phục lại tâm $O$ và bán kính $R = %s\\text{ cm}$ của đường tròn ban đầu.\n%s' % (str(R), tikz_code))
    list_1 = ['\\True Tâm $O$ là giao điểm đường trung trực của hai dây cung $AB$ và $BC$', 'Tâm $O$ là giao điểm hai đường cao hạ từ $A$ và $C$ của $\\Delta ABC$']
    lg_1 = 'Vì $OA = OB = OC = R$ nên $O$ nằm trên đường trung trực của các đoạn thẳng $AB, BC, CA$. Do đó tâm $O$ là giao điểm hai đường trung trực của $AB$ và $BC$.'

    list_2 = ['\\True Khoảng cách từ tâm $O$ đến ba điểm $A, B, C$ đều bằng $%s\\text{ cm}$' % str(R), 'Chỉ có $OA = OC = %s\\text{ cm}$ còn $OB < %s\\text{ cm}$' % (str(R), str(R))]
    lg_2 = 'Vì ba điểm $A, B, C$ cùng nằm trên đường viền tròn tâm $O$ bán kính $R = %s\\text{ cm}$ nên $OA = OB = OC = %s\\text{ cm}$.' % (str(R), str(R))

    list_3 = ['\\True Nếu $O$ nằm trên đoạn thẳng $AC$ thì $AC = %s\\text{ cm}$ và $\\Delta ABC$ vuông tại $B$' % str(ac), 'Nếu $O$ nằm trên đoạn thẳng $AC$ thì $\\Delta ABC$ vuông tại $A$']
    lg_3 = 'Nếu $O$ nằm trên đoạn $AC$ thì $AC = OA + OC = %s\\text{ cm}$ và $\\Delta ABC$ nhận $O$ làm giao điểm ba đường trung trực nằm trên cạnh $AC$ nên vuông tại $B$.' % str(ac)

    list_4 = ['\\True Độ dài dây cung $AB$ luôn nhỏ hơn hoặc bằng $%s\\text{ cm}$' % str(ac), 'Độ dài bán kính $R$ luôn nhỏ hơn $\\dfrac{1}{2}AB$']
    lg_4 = 'Theo bất đẳng thức tam giác (hoặc khi $O \\in AB$), $AB \\le OA + OB = 2R = %s\\text{ cm}$, tức $R \\ge \\dfrac{1}{2}AB$.' % str(ac)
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
