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

def bt_dang12_p3_b2_c4_hh6(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (-1.5,0); \\coordinate (C) at (1.5,0); \\coordinate (O) at (0,0);\n'
        '\\coordinate (B) at (0.75,1.299); \\coordinate (A) at (-0.75,1.299);\n'
        '\\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle;\n'
        '\\draw[line width=1pt, dashed] (O)--(A) (O)--(B);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    kieu = random.choice(['tong_3', 'goc_nhon', 'goc_tu'])
    a = random.randint(3, 10)
    if kieu == 'tong_3':
        ans = 300
        kq_str = '300'
        noidungcauhoi = ('Cho hình thang cân $ABCD$ được ghép bởi $3$ hình tam giác đều $OAD$, $OAB$ và $OBC$ có cạnh bằng $%s\\text{ cm}$ (với $O$ là điểm chính giữa đáy lớn $DC$, như hình vẽ). Tổng số đo ba góc $\\widehat{A} + \\widehat{B} + \\widehat{C}$ bằng bao nhiêu độ?\n%s' % (a, tikz))
        loigiai = (
            'Vì ba tam giác $OAD, OAB, OBC$ đều là tam giác đều nên mỗi góc trong của chúng bằng $60^\\circ$.\\\\'
            'Do đó $\\widehat{C} = 60^\\circ$, còn $\\widehat{A} = 60^\\circ + 60^\\circ = 120^\\circ$ và $\\widehat{B} = 60^\\circ + 60^\\circ = 120^\\circ$.\\\\'
            'Vậy $\\widehat{A} + \\widehat{B} + \\widehat{C} = 120^\\circ + 120^\\circ + 60^\\circ = 300^\\circ$.\\\\'
            'Vậy đáp án là $300$.'
        )
    elif kieu == 'goc_nhon':
        kq_str = '60'
        noidungcauhoi = ('Cho hình thang cân $ABCD$ được ghép bởi $3$ hình tam giác đều $OAD$, $OAB$ và $OBC$ có cạnh bằng $%s\\text{ cm}$ như hình vẽ. Số đo góc $\\widehat{D}$ của hình thang cân bằng bao nhiêu độ?\n%s' % (a, tikz))
        loigiai = ('Vì $OAD$ là tam giác đều nên $\\widehat{D} = 60^\\circ$.\\\\Vậy đáp án là $60$.')
    else:
        kq_str = '120'
        noidungcauhoi = ('Cho hình thang cân $ABCD$ được ghép bởi $3$ hình tam giác đều $OAD$, $OAB$ và $OBC$ có cạnh bằng $%s\\text{ cm}$ như hình vẽ. Số đo góc $\\widehat{B}$ của hình thang cân bằng bao nhiêu độ?\n%s' % (a, tikz))
        loigiai = ('Góc $\\widehat{B} = \\widehat{ABO} + \\widehat{OBC} = 60^\\circ + 60^\\circ = 120^\\circ$.\\\\Vậy đáp án là $120$.')

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
