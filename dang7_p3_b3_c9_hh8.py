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

def bt_dang7_p3_b3_c9_hh8(self):
    # Dạng 7: Tính diện tích hình thoi khi biết chu vi và độ dài một đường chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]
        oa0, ob0, ab0 = random.choice(bo_ba)
        k = randint(1, 3)
        oa = k * oa0
        ob = k * ob0
        ab = k * ab0
        chu_vi = 4 * ab
        ac = 2 * oa
        bd = 2 * ob
        dien_tich = (ac * bd) // 2
        ab_sq = ab ** 2
        oa_sq = oa ** 2
        ob_sq = ob ** 2
        kq_str = str(dien_tich)

        noidungcauhoi = ('''Một hình thoi $ABCD$ có chu vi bằng $%s~\\text{cm}$ và độ dài đường chéo $AC = %s~\\text{cm}$. Tính diện tích của hình thoi đó (đơn vị: $\\text{cm}^2$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (O) at (0,0);
        \\coordinate (A) at (-2.2,0);
        \\coordinate (C) at (2.2,0);
        \\coordinate (B) at (0,1.4);
        \\coordinate (D) at (0,-1.4);
        \\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);
        \\draw[line width=1pt] (0,0.2)--(0.2,0.2)--(0.2,0);
        \\fill (A) circle (1pt) node[left] {$A$};
        \\fill (B) circle (1pt) node[above] {$B$};
        \\fill (C) circle (1pt) node[right] {$C$};
        \\fill (D) circle (1pt) node[below] {$D$};
        \\fill (O) circle (1pt) node[below left] {$O$};
        \\end{tikzpicture}
        \\end{center}''' % (chu_vi, ac))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $O$ là giao điểm của hai đường chéo $AC$ và $BD$ của hình thoi $ABCD$.\\
        Vì hình thoi có bốn cạnh bằng nhau nên độ dài cạnh hình thoi là:\\
        $AB = \\dfrac{%s}{4} = %s~(\\text{cm})$.\\
        Theo tính chất hình thoi, hai đường chéo $AC$ và $BD$ vuông góc với nhau tại trung điểm $O$ của mỗi đường, nên:\\
        $OA = \\dfrac{AC}{2} = \\dfrac{%s}{2} = %s~(\\text{cm})$ và $\\widehat{AOB} = 90^\\circ$.\\
        Áp dụng định lí Pythagore cho tam giác $AOB$ vuông tại $O$, ta có:\\
        $OB^2 = AB^2 - OA^2 = %s^2 - %s^2 = %s - %s = %s$.\\
        Suy ra $OB = \\sqrt{%s} = %s~(\\text{cm})$, do đó $BD = 2 \\cdot OB = 2 \\cdot %s = %s~(\\text{cm})$.\\
        Diện tích của hình thoi $ABCD$ là:\\
        $S_{ABCD} = \\dfrac{1}{2} \\cdot AC \\cdot BD = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s~(\\text{cm}^2)$.'''
                   % (chu_vi, ab,
                      ac, oa,
                      ab, oa, ab_sq, oa_sq, ob_sq,
                      ob_sq, ob, ob, bd,
                      ac, bd, dien_tich))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
