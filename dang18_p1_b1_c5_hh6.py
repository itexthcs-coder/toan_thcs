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

def bt_dang18_p1_b1_c5_hh6(self):
    # Dạng 18: Tìm điểm chồng khít qua trục đối xứng trên lưới ô vuông (TikZ)
    cfg = random.choice(['doc_1', 'doc_2', 'ngang_1', 'ngang_2'])
    pts = ['A', 'B', 'C', 'D']
    random.shuffle(pts)
    p_true, p_f1, p_f2, p_f3 = pts[0], pts[1], pts[2], pts[3]

    grid = '\\draw[step=0.6cm, black!25, very thin] (0,0) grid (4.8,3.6);\n'

    if cfg == 'doc_1':
        # Truc x = 2.4 (o thu 4), M tai (1.2, 2.4), doi xung tai (3.6, 2.4)
        ax_draw = '\\draw[line width=1.1pt, dashed] (2.4,-0.3)--(2.4,3.9) node[above] {$d$};\n'
        m_pt = (1.2, 2.4)
        t_pt = (3.6, 2.4)
        f_pts = [(3.0, 2.4), (3.6, 1.8), (4.2, 2.4)]
        mota = 'Điểm $M$ nằm bên trái trục đối xứng thẳng đứng $d$ và cách $d$ đúng $2$ ô vuông. Khi gấp theo $d$, ảnh đối xứng của $M$ phải nằm cùng hàng ngang bên phải $d$ và cũng cách $d$ đúng $2$ ô vuông, tức là điểm $%s$.' % (p_true)
    elif cfg == 'doc_2':
        # Truc x = 2.4, M tai (0.6, 1.2), doi xung tai (4.2, 1.2)
        ax_draw = '\\draw[line width=1.1pt, dashed] (2.4,-0.3)--(2.4,3.9) node[above] {$d$};\n'
        m_pt = (0.6, 1.2)
        t_pt = (4.2, 1.2)
        f_pts = [(3.6, 1.2), (4.2, 1.8), (3.6, 2.4)]
        mota = 'Điểm $M$ nằm bên trái trục đối xứng thẳng đứng $d$ và cách $d$ đúng $3$ ô vuông. Khi gấp theo $d$, ảnh của $M$ nằm cùng hàng ngang bên phải $d$ và cách $d$ đúng $3$ ô vuông, đó là điểm $%s$.' % (p_true)
    elif cfg == 'ngang_1':
        # Truc y = 1.8 (hang thu 3), M tai (1.2, 3.0), doi xung tai (1.2, 0.6)
        ax_draw = '\\draw[line width=1.1pt, dashed] (-0.3,1.8)--(5.1,1.8) node[right] {$d$};\n'
        m_pt = (1.2, 3.0)
        t_pt = (1.2, 0.6)
        f_pts = [(1.2, 1.2), (1.8, 0.6), (3.6, 0.6)]
        mota = 'Điểm $M$ nằm phía trên trục đối xứng nằm ngang $d$ và cách $d$ đúng $2$ ô vuông. Khi gấp theo $d$, điểm chồng khít với $M$ nằm cùng cột dọc phía dưới $d$ và cách $d$ đúng $2$ ô vuông, đó là điểm $%s$.' % (p_true)
    else:
        # Truc y = 1.8, M tai (3.6, 0.6), doi xung tai (3.6, 3.0)
        ax_draw = '\\draw[line width=1.1pt, dashed] (-0.3,1.8)--(5.1,1.8) node[right] {$d$};\n'
        m_pt = (3.6, 0.6)
        t_pt = (3.6, 3.0)
        f_pts = [(3.6, 2.4), (3.0, 3.0), (1.2, 3.0)]
        mota = 'Điểm $M$ nằm phía dưới trục đối xứng nằm ngang $d$ và cách $d$ đúng $2$ ô vuông. Khi gấp theo $d$, điểm chồng khít với $M$ nằm cùng cột dọc phía trên $d$ và cách $d$ đúng $2$ ô vuông, đó là điểm $%s$.' % (p_true)

    pt_draws = (
        '\\fill (%s,%s) circle (1.6pt) node[above left] {$M$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[above right] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[above right] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[below right] {$%s$};\n'
        '\\fill (%s,%s) circle (1.6pt) node[below right] {$%s$};\n'
        % (
            m_pt[0], m_pt[1],
            t_pt[0], t_pt[1], p_true,
            f_pts[0][0], f_pts[0][1], p_f1,
            f_pts[1][0], f_pts[1][1], p_f2,
            f_pts[2][0], f_pts[2][1], p_f3
        )
    )
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        + grid + ax_draw + pt_draws +
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông dưới đây, cho điểm $M$, đường thẳng $d$ và bốn điểm $A, B, C, D$. Nếu gấp tờ giấy theo đường thẳng $d$, điểm $M$ sẽ chồng khít lên điểm nào?\n%s'
        % (tikz)
    )
    da = 'Điểm $%s$' % (p_true)
    das1 = 'Điểm $%s$' % (p_f1)
    das2 = 'Điểm $%s$' % (p_f2)
    das3 = 'Điểm $%s$' % (p_f3)

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(mota) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
