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

def bt_dang15_p1_b2_c5_hh6(self):
    # Dạng 15: Nhận biết hình có tâm đối xứng thu được khi gấp giấy 2 lần và cắt (Thực hành 1, 2 & Bài 5.10, TikZ)
    mau = random.choice(['chu_h', 'chu_i', 'chu_x', 'sao_4', 'hoa_4'])

    if mau == 'chu_h':
        da = 'Chữ cái $H$'
        s = ['Chữ cái $A$', 'Chữ cái $M$', 'Chữ cái $T$', 'Chữ cái $E$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0) rectangle (1.6,1.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.25)--(0,2.05) node[above] {Nếp gấp $1$};\n'
            '\\draw[line width=1pt, dashed] (-0.25,0)--(1.85,0) node[right] {Nếp gấp $2$};\n'
            '\\draw[line width=1.2pt] (0,0.35)--(0.95,0.35)--(0.95,1.5)--(1.3,1.5)--(1.3,0);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = 'Tờ giấy được gấp $2$ lần theo hai trục đối xứng vuông góc (nếp gấp đứng bên trái và nếp gấp ngang bên dưới). Khi mở hết tờ giấy ra, ta thu được chữ cái $H$ (với nét ngang ở giữa và hai nét đứng ở hai bên).'
    elif mau == 'chu_i':
        da = 'Chữ cái $I$'
        s = ['Chữ cái $L$', 'Chữ cái $T$', 'Chữ cái $F$', 'Chữ cái $U$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0) rectangle (1.6,1.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.25)--(0,2.05) node[above] {Nếp gấp $1$};\n'
            '\\draw[line width=1pt, dashed] (-0.25,0)--(1.85,0) node[right] {Nếp gấp $2$};\n'
            '\\draw[line width=1.2pt] (0,1.5)--(1.2,1.5)--(1.2,1.15)--(0.3,1.15)--(0.3,0);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = 'Tờ giấy gấp $2$ lần theo hai nếp gấp vuông góc. Khi mở tờ giấy ra, ta được thanh dọc ở giữa và hai thanh ngang ở trên và dưới, tạo thành chữ cái $I$.'
    elif mau == 'chu_x':
        da = 'Chữ cái $X$'
        s = ['Chữ cái $V$', 'Chữ cái $Y$', 'Chữ cái $K$', 'Chữ cái $M$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0) rectangle (1.6,1.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.25)--(0,2.05) node[above] {Nếp gấp $1$};\n'
            '\\draw[line width=1pt, dashed] (-0.25,0)--(1.85,0) node[right] {Nếp gấp $2$};\n'
            '\\draw[line width=1.2pt] (0,0.45)--(0.95,1.5)--(1.3,1.5)--(0.28,0.28)--(0.28,0);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = 'Khi mở phẳng mảnh giấy qua cả hai nếp gấp vuông góc, hai nét xiên giao nhau tại tâm tạo thành chữ cái $X$ có tâm đối xứng.'
    elif mau == 'sao_4':
        da = 'Hình ngôi sao $4$ cánh đều'
        s = ['Hình tam giác đều', 'Hình ngôi sao $5$ cánh đều', 'Hình thang cân']
        das1, das2, das3 = s[0], s[1], s[2]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0) rectangle (1.6,1.6);\n'
            '\\draw[line width=1pt, dashed] (0,-0.25)--(0,1.85) node[above] {Nếp gấp $1$};\n'
            '\\draw[line width=1pt, dashed] (-0.25,0)--(1.85,0) node[right] {Nếp gấp $2$};\n'
            '\\draw[line width=1.2pt] (0,1.4)--(0.45,0.45)--(1.4,0);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = 'Mảnh giấy gấp đôi hai lần theo hai trục vuông góc, cắt đường gấp khúc lõm vào từ đỉnh trên xuống chân phải. Khi mở ra ta thu được hình ngôi sao $4$ cánh có tâm đối xứng tại giao điểm hai nếp gấp.'
    else:
        da = 'Hình bông hoa $4$ cánh đối xứng'
        s = ['Hình tam giác cân', 'Hình ngôi sao $3$ cánh', 'Hình bình hành']
        das1, das2, das3 = s[0], s[1], s[2]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0) rectangle (1.6,1.6);\n'
            '\\draw[line width=1pt, dashed] (0,-0.25)--(0,1.85) node[above] {Nếp gấp $1$};\n'
            '\\draw[line width=1pt, dashed] (-0.25,0)--(1.85,0) node[right] {Nếp gấp $2$};\n'
            '\\draw[line width=1.2pt] (0,1.1) arc (180:0:0.4) arc (90:-90:0.4);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = 'Đường cắt gồm hai cung tròn nối tiếp nhau trên mảnh giấy gấp $4$. Khi mở ra ta thu được bông hoa $4$ cánh có tâm đối xứng tại giao điểm hai nếp gấp.'

    noidungcauhoi = (
        'Gấp đôi một tờ giấy hình chữ nhật hai lần liên tiếp theo hai đường nếp gấp vuông góc với nhau, rồi cắt theo đường nét liền đậm như hình vẽ dưới đây. Khi mở toàn bộ mảnh giấy cắt được ra, ta thu được hình nào?\n%s'
        % (tikz)
    )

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
