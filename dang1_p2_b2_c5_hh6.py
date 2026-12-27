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

def bt_dang1_p2_b2_c5_hh6(self):
    # Dạng 1: Phân tích tính chất hình bình hành qua tâm đối xứng O (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    ab = random.choice([6, 8, 10])
    bc = random.choice([4, 5])
    oa = random.choice([4, 5, 6])
    ob = random.choice([3, 4])
    while ob == oa:
        ob = 3
    alpha = random.choice([60, 65, 70, 75])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,0);\n'
        '\\coordinate (%s) at (3.6,0);\n'
        '\\coordinate (%s) at (4.6,2.0);\n'
        '\\coordinate (%s) at (1.0,2.0);\n'
        '\\coordinate (O) at (2.3,1.0);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (%s)--(%s) (%s)--(%s);\n'
        '\\fill (O) circle (1.2pt) node[above] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d3, d2, d1, d0, d0, d1, d2, d3, d0, d2, d1, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình bình hành $%s$ có $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$, góc $\\widehat{%s} = %s^\\circ$ và hai đường chéo $%s%s, %s%s$ cắt nhau tại $O$ với $O%s = %s\\text{ cm}$, $O%s = %s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, d0, d1, ab, d1, d2, bc, d3, alpha, d0, d2, d1, d3, d0, oa, d1, ob, tikz)
    )

    l1 = [
        ('\\True Hình bình hành $%s$ có tâm đối xứng là $O$ nhưng không có trục đối xứng' % (ten),
         'Đúng. Hình bình hành $%s$ có $%s%s \\neq %s%s$ và $\\widehat{%s} = %s^\\circ \\neq 90^\\circ$ nên không có trục đối xứng nào, nhưng có tâm đối xứng là giao điểm $O$ của hai đường chéo.' % (ten, d0, d1, d1, d2, d3, alpha)),
        ('Hình bình hành $%s$ vừa có tâm đối xứng $O$ vừa có $2$ trục đối xứng là hai đường chéo' % (ten),
         'Sai. Hai đường chéo của hình bình hành nói chung không phải trục đối xứng (chỉ là trục đối xứng khi là hình thoi hoặc hình vuông).')
    ]
    l2 = [
        ('\\True Độ dài đường chéo $%s%s = %s\\text{ cm}$ và độ dài đường chéo $%s%s = %s\\text{ cm}$' % (d0, d2, 2 * oa, d1, d3, 2 * ob),
         'Đúng. Khi quay hình bình hành một nửa vòng quanh tâm đối xứng $O$, $O%s$ chồng khít lên $O%s$ và $O%s$ chồng khít lên $O%s$, nên $%s%s = 2 \\cdot %s = %s\\text{ cm}$ và $%s%s = 2 \\cdot %s = %s\\text{ cm}$.' % (d0, d2, d1, d3, d0, d2, oa, 2 * oa, d1, d3, ob, 2 * ob)),
        ('Độ dài hai đường chéo lần lượt là $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$' % (d0, d2, oa, d1, d3, ob),
         'Sai. Điểm $O$ là trung điểm mỗi đường chéo nên $%s%s = 2 \\cdot %s = %s\\text{ cm}$ và $%s%s = 2 \\cdot %s = %s\\text{ cm}$.' % (d0, d2, oa, 2 * oa, d1, d3, ob, 2 * ob))
    ]
    l3 = [
        ('\\True Số đo góc $\\widehat{%s} = %s^\\circ$ và chu vi hình bình hành $%s$ bằng $%s\\text{ cm}$' % (d1, alpha, ten, 2 * (ab + bc)),
         'Đúng. Khi quay nửa vòng quanh $O$, góc $\\widehat{%s}$ chồng khít lên góc $\\widehat{%s}$ nên $\\widehat{%s} = %s^\\circ$; cạnh $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ nên chu vi là $2 \\cdot (%s + %s) = %s\\text{ cm}$.' % (d3, d1, d1, alpha, d2, d3, ab, d3, d0, bc, ab, bc, 2 * (ab + bc))),
        ('Số đo góc $\\widehat{%s}$ bằng $%s^\\circ$' % (d1, 180 - alpha),
         'Sai. Qua tâm đối xứng $O$, đỉnh $%s$ trùng khít đỉnh $%s$ nên $\\widehat{%s} = \\widehat{%s} = %s^\\circ$.' % (d3, d1, d1, d3, alpha))
    ]
    l4 = [
        ('\\True Khi quay hình bình hành $%s$ một nửa vòng quanh $O$, đoạn thẳng $%s%s$ chồng khít lên đoạn thẳng $%s%s$' % (ten, d0, d1, d2, d3),
         'Đúng. Khi quay nửa vòng quanh $O$, $%s$ trùng $%s$ và $%s$ trùng $%s$ nên cạnh $%s%s$ chồng khít lên cạnh đối diện $%s%s$.' % (d0, d2, d1, d3, d0, d1, d2, d3)),
        ('Khi quay hình bình hành $%s$ một nửa vòng quanh $O$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (ten, d0, d1),
         'Sai. Quay nửa vòng quanh tâm đối xứng $O$, đỉnh $%s$ phải chồng khít lên đỉnh đối diện $%s$, không phải đỉnh kề $%s$.' % (d0, d2, d1))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
