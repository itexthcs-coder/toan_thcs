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

def bt_dang3_p2_b1_c5_hh6(self):
    # Dạng 3: Phân tích các trục đối xứng của hình lục giác đều ABCDEF (TikZ)
    ten = random.choice(['ABCDEF', 'MNPQRS'])
    p0, p1, p2, p3, p4, p5 = ten[0], ten[1], ten[2], ten[3], ten[4], ten[5]
    a = random.choice([3, 4, 5, 6, 7])
    cc = 2 * a
    cv = 6 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (120:1.7);\n'
        '\\coordinate (%s) at (60:1.7);\n'
        '\\coordinate (%s) at (0:1.7);\n'
        '\\coordinate (%s) at (-60:1.7);\n'
        '\\coordinate (%s) at (-120:1.7);\n'
        '\\coordinate (%s) at (180:1.7);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (%s)--(%s) (%s)--(%s) (%s)--(%s);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (p0, p1, p2, p3, p4, p5, p0, p1, p2, p3, p4, p5, p0, p3, p1, p4, p2, p5, p0, p0, p1, p1, p2, p2, p3, p3, p4, p4, p5, p5)
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $%s$ có độ dài cạnh bằng $%s\\text{ cm}$ và ba đường chéo chính cắt nhau tại $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, a, tikz)
    )

    l1 = [
        ('\\True Hình lục giác đều $%s$ có tất cả $6$ trục đối xứng' % (ten),
         'Đúng. Hình lục giác đều $%s$ có $6$ trục đối xứng gồm $3$ đường chéo chính ($%s%s, %s%s, %s%s$) và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện.' % (ten, p0, p3, p1, p4, p2, p5)),
        ('Hình lục giác đều $%s$ chỉ có $3$ trục đối xứng là ba đường chéo chính $%s%s, %s%s, %s%s$' % (ten, p0, p3, p1, p4, p2, p5),
         'Sai. Ngoài $3$ đường chéo chính, hình lục giác đều còn có $3$ trục đối xứng đi qua trung điểm các cặp cạnh đối diện, tổng cộng có $6$ trục.')
    ]
    l2 = [
        ('\\True Đường thẳng chứa đường chéo phụ $%s%s$ không phải là trục đối xứng của hình lục giác đều $%s$' % (p0, p2, ten),
         'Đúng. Đường chéo phụ $%s%s$ chia lục giác đều thành một tam giác và một ngũ giác không chồng khít lên nhau khi gấp nên không phải trục đối xứng.' % (p0, p2)),
        ('Mọi đường chéo nối hai đỉnh bất kì của hình lục giác đều $%s$ đều là trục đối xứng' % (ten),
         'Sai. Chỉ có $3$ đường chéo chính ($%s%s, %s%s, %s%s$) mới là trục đối xứng; các đường chéo phụ như $%s%s$ không phải trục đối xứng.' % (p0, p3, p1, p4, p2, p5, p0, p2))
    ]
    l3 = [
        ('\\True Khi gấp hình theo đường thẳng chứa đường chéo chính $%s%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (p0, p3, p1, p5),
         'Đúng. Đường chéo chính $%s%s$ là trục đối xứng của lục giác đều $%s$, biến cặp đỉnh đối xứng hai bên là $%s$ và $%s$ chồng khít lên nhau.' % (p0, p3, ten, p1, p5)),
        ('Khi gấp hình theo đường thẳng chứa đường chéo chính $%s%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (p0, p3, p1, p4),
         'Sai. Khi gấp theo đường chéo chính $%s%s$, đỉnh đối xứng với $%s$ là đỉnh $%s$, không phải đỉnh $%s$.' % (p0, p3, p1, p5, p4))
    ]
    l4 = [
        ('\\True Độ dài đường chéo chính $%s%s$ bằng $%s\\text{ cm}$ và chu vi lục giác đều $%s$ bằng $%s\\text{ cm}$' % (p0, p3, cc, ten, cv),
         'Đúng. Đường chéo chính bằng $2$ lần cạnh nên $%s%s = 2 \\cdot %s = %s\\text{ cm}$, chu vi bằng $6 \\cdot %s = %s\\text{ cm}$.' % (p0, p3, a, cc, a, cv)),
        ('Độ dài đường chéo chính $%s%s$ bằng $%s\\text{ cm}$' % (p0, p3, a),
         'Sai. Trong hình lục giác đều, đường chéo chính gấp đôi cạnh, tức là $%s%s = 2 \\cdot %s = %s\\text{ cm}$.' % (p0, p3, a, cc))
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
