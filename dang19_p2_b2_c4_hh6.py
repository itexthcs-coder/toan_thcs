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

def bt_dang19_p2_b2_c4_hh6(self):
    a = random.choice([30, 35, 40, 45])
    d1 = random.choice([40, 50, 60])
    d2 = random.choice([30, 36, 44])
    dt_hcn = d1 * (d2 // 2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.8,0); \\coordinate (B) at (0,1.4);\n'
        '\\coordinate (C) at (1.8,0); \\coordinate (D) at (0,-1.4);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$}; \\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Bạn An làm một chiếc diều hình thoi $ABCD$ có độ dài mỗi cạnh bằng $%s\\text{ cm}$, hai thanh tre đặt theo hai đường chéo có chiều dài $AC = %s\\text{ cm}$ và $BD = %s\\text{ cm}$ giao nhau tại $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, d1, d2, tikz))

    l1 = [
        '\\True Tại điểm giao $O$, hai thanh tre $AC$ và $BD$ vuông góc với nhau ($\\widehat{AOB} = 90^\\circ$)',
        'Tại điểm giao $O$, hai thanh tre $AC$ và $BD$ tạo với nhau một góc $60^\\circ$'
    ]
    lg1 = ('Trong hình thoi $ABCD$, hai đường chéo $AC$ và $BD$ vuông góc với nhau tại $O$.')

    l2 = [
        '\\True Tổng độ dài dây viền quanh $4$ cạnh của chiếc diều là $%s\\text{ cm}$' % (4 * a),
        'Tổng độ dài dây viền quanh $4$ cạnh của chiếc diều là $%s\\text{ cm}$' % (d1 + d2)
    ]
    lg2 = ('Chu vi hình thoi cạnh $%s\\text{ cm}$ là $4 \\cdot %s = %s\\text{ (cm)}$.' % (a, a, 4 * a))

    l3 = [
        '\\True Tổng chiều dài hai thanh tre làm đường chéo là $%s\\text{ cm}$, và đoạn $OB = %s\\text{ cm}$' % (d1 + d2, d2 // 2),
        'Độ dài đoạn $OA$ bằng $%s\\text{ cm}$' % (d1)
    ]
    lg3 = ('Tổng độ dài hai thanh tre là $%s + %s = %s\\text{ (cm)}$; hai đường chéo hình thoi cắt nhau tại trung điểm $O$ của mỗi đường nên $OB = %s : 2 = %s\\text{ (cm)}$ và $OA = %s : 2 = %s\\text{ (cm)}$.' % (d1, d2, d1 + d2, d2, d2 // 2, d1, d1 // 2))

    l4 = [
        '\\True Khi cắt giấy hình thoi theo hai đường chéo rồi ghép $4$ mảnh thành hình chữ nhật kích thước $AC \\times OB$, diện tích giấy dán vừa đủ mặt diều là $%s\\text{ cm}^2$' % (dt_hcn),
        'Diện tích giấy dán mặt diều bằng $%s\\text{ cm}^2$' % (d1 * d2)
    ]
    lg4 = ('Theo cách ghép ở Bài tập 4.14, diện tích mặt diều hình thoi bằng diện tích hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, tức là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d1, d2 // 2, d1, d2 // 2, dt_hcn))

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
