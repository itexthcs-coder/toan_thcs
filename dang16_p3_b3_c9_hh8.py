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

def bt_dang16_p3_b3_c9_hh8(self):
    # Dạng 16: Bài toán thực tế - Cái thang dựa tường bị trượt chân
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        loai = choice([1, 2])
        if loai == 1:
            k = randint(1, 5)
            L = 5 * k
            x1 = 3 * k
            y1 = 4 * k
            truot = k
            x2 = 4 * k
            y2 = 3 * k
            tut = y1 - y2
        else:
            k = randint(1, 3)
            L = 25 * k
            x1 = 7 * k
            y1 = 24 * k
            truot = 8 * k
            x2 = 15 * k
            y2 = 20 * k
            tut = y1 - y2

        L_sq = L ** 2
        x1_sq = x1 ** 2
        y1_sq = y1 ** 2
        x2_sq = x2 ** 2
        y2_sq = y2 ** 2
        kq_str = str(tut)

        noidungcauhoi = ('''Một chiếc thang dài $%s~\\text{m}$ dựa vào một bức tường thẳng đứng, ban đầu chân thang cách chân tường $%s~\\text{m}$. Do mặt đất trơn nên chân thang bị trượt ra xa chân tường thêm $%s~\\text{m}$ nữa. Hỏi đầu thang trên tường bị tụt xuống bao nhiêu mét?\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (O) at (0,0);
        \\coordinate (A) at (0,3.0);
        \\coordinate (C) at (0,2.1);
        \\coordinate (B) at (2.1,0);
        \\coordinate (D) at (3.0,0);
        \\draw[line width=1pt] (0,3.5)--(O)--(3.6,0);
        \\draw[line width=1pt] (A)--(B);
        \\draw[line width=1pt, dashed] (C)--(D);
        \\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);
        \\fill (O) circle (1pt) node[below left] {$O$};
        \\fill (A) circle (1pt) node[left] {$A$};
        \\fill (C) circle (1pt) node[left] {$C$};
        \\fill (B) circle (1pt) node[below] {$B$};
        \\fill (D) circle (1pt) node[below] {$D$};
        \\end{tikzpicture}
        \\end{center}''' % (L, x1, truot))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $O$ là chân tường, $AB$ là vị trí ban đầu của thang ($A$ trên tường, $B$ trên mặt đất) và $CD$ là vị trí của thang sau khi bị trượt ($C$ trên tường, $D$ trên mặt đất). Ta có $AB = CD = %s~(\\text{m})$ và $\\widehat{AOB} = 90^\\circ$.\\
        Ban đầu chân thang cách chân tường $OB = %s~(\\text{m})$. Áp dụng định lí Pythagore cho tam giác $AOB$ vuông tại $O$, độ cao ban đầu của đầu thang là:\\
        $OA^2 = AB^2 - OB^2 = %s^2 - %s^2 = %s - %s = %s \\Rightarrow OA = %s~(\\text{m})$.\\
        Sau khi trượt thêm $%s~(\\text{m})$, chân thang cách chân tường một khoảng là:\\
        $OD = OB + BD = %s + %s = %s~(\\text{m})$.\\
        Áp dụng định lí Pythagore cho tam giác $COD$ vuông tại $O$, độ cao mới của đầu thang là:\\
        $OC^2 = CD^2 - OD^2 = %s^2 - %s^2 = %s - %s = %s \\Rightarrow OC = %s~(\\text{m})$.\\
        \\begin{center}
        \\begin{tabular}{|c|c|c|c|}
        \\hline
        Trạng thái & Chiều dài thang ($\\text{m}$) & Cách chân tường ($\\text{m}$) & Độ cao đầu thang ($\\text{m}$) \\\\
        \\hline
        Ban đầu & $%s$ & $%s$ & $%s$ \\\\
        \\hline
        Sau khi trượt & $%s$ & $%s$ & $%s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}
        Vậy đầu thang trên tường bị tụt xuống một đoạn là:\\
        $AC = OA - OC = %s - %s = %s~(\\text{m})$.'''
                   % (L,
                      x1, L, x1, L_sq, x1_sq, y1_sq, y1,
                      truot, x1, truot, x2,
                      L, x2, L_sq, x2_sq, y2_sq, y2,
                      L, x1, y1, L, x2, y2,
                      y1, y2, tut))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
