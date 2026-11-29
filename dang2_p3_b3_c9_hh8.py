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

def bt_dang2_p3_b3_c9_hh8(self):
    # Dạng 2: Tính tổng hai cạnh góc vuông khi biết cạnh huyền và hiệu hai cạnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41), (20, 21, 29)]
        a0, b0, c0 = random.choice(bo_ba)
        k = randint(1, 10)
        a = k * a0
        b = k * b0
        c = k * c0
        hieu = b - a
        tong = b + a
        c_sq = c ** 2
        hieu_sq = hieu ** 2
        hai_ab = c_sq - hieu_sq
        tong_sq = c_sq + hai_ab
        kq_str = str(tong)

        noidungcauhoi = ('''Cho tam giác $ABC$ vuông tại $A$ có hiệu độ dài hai cạnh góc vuông là $%s~\\text{cm}$ và độ dài cạnh huyền là $%s~\\text{cm}$. Tính tổng độ dài hai cạnh góc vuông của tam giác $ABC$ (đơn vị: $\\text{cm}$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (A) at (0,0);
        \\coordinate (C) at (3.5,0);
        \\coordinate (B) at (0,2.1);
        \\draw[line width=1pt] (A)--(B)--(C)--cycle;
        \\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
        \\fill (A) circle (1pt) node[below left] {$A$};
        \\fill (B) circle (1pt) node[above left] {$B$};
        \\fill (C) circle (1pt) node[below right] {$C$};
        \\end{tikzpicture}
        \\end{center}''' % (hieu, c))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Giả sử $AC > AB$ (với $AB > 0, AC > 0$). Theo đề bài, hiệu độ dài hai cạnh góc vuông là $%s~\\text{cm}$ nên $AC - AB = %s$.\\
        Bình phương hai vế của đẳng thức trên, ta được:\\
        $(AC - AB)^2 = %s^2 \\Leftrightarrow AC^2 - 2 \\cdot AB \\cdot AC + AB^2 = %s$.\\
        Áp dụng định lí Pythagore cho tam giác $ABC$ vuông tại $A$, ta có:\\
        $AB^2 + AC^2 = BC^2 = %s^2 = %s$.\\
        Thay $AB^2 + AC^2 = %s$ vào biểu thức trên, ta được:\\
        $%s - 2 \\cdot AB \\cdot AC = %s \\Leftrightarrow 2 \\cdot AB \\cdot AC = %s - %s = %s$.\\
        Xét bình phương tổng độ dài hai cạnh góc vuông:\\
        $(AB + AC)^2 = AB^2 + 2 \\cdot AB \\cdot AC + AC^2 = (AB^2 + AC^2) + 2 \\cdot AB \\cdot AC = %s + %s = %s$.\\
        Vì $AB > 0$ và $AC > 0$ nên $AB + AC = \\sqrt{%s} = %s~(\\text{cm})$.\\
        Vậy tổng độ dài hai cạnh góc vuông của tam giác $ABC$ là $%s~\\text{cm}$.'''
                   % (hieu, hieu,
                      hieu, hieu_sq,
                      c, c_sq,
                      c_sq,
                      c_sq, hieu_sq, c_sq, hieu_sq, hai_ab,
                      c_sq, hai_ab, tong_sq,
                      tong_sq, tong, tong))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
