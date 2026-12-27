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

def bt_dang19_p1_b2_c5_hh6(self):
    # Dạng 19: Tính diện tích một phần khi đường thẳng đi qua tâm đối xứng O chia đôi hình phẳng (TikZ)
    hinh = random.choice(['hcn', 'hbh', 'thoi'])

    if hinh == 'hcn':
        a = random.choice([6, 8, 10, 12])
        b = random.choice([4, 5, 7])
        s_full = a * b
        ans = s_full // 2
        wrongs = [s_full, ans + 4, max(2, ans - 4)]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\fill[black!15] (0,0)--(1.3,0)--(2.7,2.2)--(0,2.2)--cycle;\n'
            '\\draw[line width=1pt] (0,0)--(4.0,0)--(4.0,2.2)--(0,2.2)--cycle;\n'
            '\\draw[line width=0.9pt, dashed] (1.0,-0.4)--(3.0,2.6) node[above] {$d$};\n'
            '\\fill (2.0,1.1) circle (1.4pt) node[below right] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình chữ nhật có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$ và tâm đối xứng $O$. Đường thẳng $d$ đi qua tâm $O$ chia hình chữ nhật thành hai phần (phần tô xám và phần trắng như hình vẽ). Diện tích phần tô xám bằng bao nhiêu?\n%s'
            % (a, b, tikz)
        )
        loigiai = (
            'Khi quay hình chữ nhật một nửa vòng quanh tâm đối xứng $O$, đường thẳng $d$ đi qua $O$ tự trùng với chính nó nên phần tô xám chồng khít lên phần trắng.\\\\'
            'Do đó diện tích phần tô xám bằng một nửa diện tích hình chữ nhật: $\\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.'
            % (a, b, ans)
        )
    elif hinh == 'hbh':
        a = random.choice([8, 10, 12, 14])
        h = random.choice([4, 6, 8])
        s_full = a * h
        ans = s_full // 2
        wrongs = [s_full, ans + 6, max(2, ans - 6)]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\fill[black!15] (0,0)--(1.6,0)--(3.0,2.0)--(1.0,2.0)--cycle;\n'
            '\\draw[line width=1pt] (0,0)--(3.6,0)--(4.6,2.0)--(1.0,2.0)--cycle;\n'
            '\\draw[line width=0.9pt, dashed] (1.3,-0.4)--(3.3,2.4) node[above] {$d$};\n'
            '\\fill (2.3,1.0) circle (1.4pt) node[below right] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình bình hành có độ dài một cạnh bằng $%s\\text{ cm}$, chiều cao tương ứng bằng $%s\\text{ cm}$ và tâm đối xứng $O$. Một đường thẳng $d$ đi qua $O$ chia hình bình hành thành hai phần (như hình vẽ). Diện tích phần tô xám bằng:\n%s'
            % (a, h, tikz)
        )
        loigiai = (
            'Vì $d$ đi qua tâm đối xứng $O$ nên khi quay nửa vòng quanh $O$, phần tô xám chồng khít lên phần trắng.\\\\'
            'Diện tích hình bình hành là $%s \\cdot %s = %s\\text{ cm}^2$, suy ra diện tích phần tô xám bằng $\\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.'
            % (a, h, s_full, s_full, ans)
        )
    else:
        d1 = random.choice([8, 10, 12])
        d2 = random.choice([4, 6])
        while d2 >= d1:
            d2 = 4
        s_full = (d1 * d2) // 2
        ans = s_full // 2
        wrongs = [s_full, d1 * d2, ans + 4]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\fill[black!15] (-2.2,0)--(0,1.4)--(0.8,0.89)--(-0.8,-0.89)--cycle;\n'
            '\\draw[line width=1pt] (-2.2,0)--(0,1.4)--(2.2,0)--(0,-1.4)--cycle;\n'
            '\\draw[line width=0.9pt, dashed] (-1.2,-1.33)--(1.2,1.33) node[above right] {$d$};\n'
            '\\fill (0,0) circle (1.4pt) node[below right] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình thoi có độ dài hai đường chéo là $%s\\text{ cm}$ và $%s\\text{ cm}$, tâm đối xứng $O$. Đường thẳng $d$ đi qua tâm $O$ chia hình thoi thành hai phần (như hình vẽ). Diện tích phần tô xám bằng:\n%s'
            % (d1, d2, tikz)
        )
        loigiai = (
            'Diện tích hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$. Vì đường thẳng $d$ đi qua tâm đối xứng $O$ chia hình thoi thành hai phần chồng khít nhau khi quay nửa vòng quanh $O$, nên diện tích phần tô xám là $\\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.'
            % (d1, d2, s_full, s_full, ans)
        )

    da = '$%s\\text{ cm}^2$' % (ans)
    das1, das2, das3 = '$%s\\text{ cm}^2$' % (wrongs[0]), '$%s\\text{ cm}^2$' % (wrongs[1]), '$%s\\text{ cm}^2$' % (wrongs[2])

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
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
