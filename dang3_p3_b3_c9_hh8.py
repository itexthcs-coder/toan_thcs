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

def bt_dang3_p3_b3_c9_hh8(self):
    # Dạng 3: Tính cạnh huyền khi biết đường cao và hình chiếu của một cạnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
        a0, b0, c0 = random.choice(bo_ba)
        m = randint(1, 5)
        k = m * a0
        eh = k * a0
        dh = k * b0
        de = k * c0
        de_sq = de ** 2
        dh_sq = dh ** 2
        eh_sq = eh ** 2
        ef = de_sq // eh
        kq_str = str(ef)

        noidungcauhoi = ('''Cho tam giác $DEF$ vuông tại $D$, đường cao $DH = %s~\\text{cm}$. Biết độ dài hình chiếu của cạnh góc vuông $DE$ trên cạnh huyền $EF$ là $EH = %s~\\text{cm}$. Tính độ dài cạnh huyền $EF$ (đơn vị: $\\text{cm}$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (E) at (0,0);
        \\coordinate (F) at (4.5,0);
        \\coordinate (H) at (1.5,0);
        \\coordinate (D) at (1.5,2.12);
        \\draw[line width=1pt] (D)--(E)--(F)--cycle (D)--(H);
        \\draw[line width=1pt] (1.5,0.22)--(1.72,0.22)--(1.72,0);
        \\fill (D) circle (1pt) node[above] {$D$};
        \\fill (E) circle (1pt) node[below left] {$E$};
        \\fill (F) circle (1pt) node[below right] {$F$};
        \\fill (H) circle (1pt) node[below] {$H$};
        \\end{tikzpicture}
        \\end{center}''' % (dh, eh))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Áp dụng định lí Pythagore cho tam giác $DHE$ vuông tại $H$, ta có:\\
        $DE^2 = DH^2 + EH^2 = %s^2 + %s^2 = %s + %s = %s$.\\
        Suy ra $DE = \\sqrt{%s} = %s~(\\text{cm})$.\\
        Xét tam giác $DEF$ và tam giác $HED$ có:\\
        $\\widehat{EDF} = \\widehat{EHD} = 90^\\circ$ và góc $E$ chung.\\
        Do đó $\\Delta DEF \\backsim \\Delta HED$ (g.g), suy ra $\\dfrac{DE}{HE} = \\dfrac{EF}{ED}$ hay $DE^2 = EH \\cdot EF$.\\
        Từ đó tính được độ dài cạnh huyền $EF$ là:\\
        $EF = \\dfrac{DE^2}{EH} = \\dfrac{%s}{%s} = %s~(\\text{cm})$.'''
                   % (dh, eh, dh_sq, eh_sq, de_sq,
                      de_sq, de,
                      de_sq, eh, ef))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
