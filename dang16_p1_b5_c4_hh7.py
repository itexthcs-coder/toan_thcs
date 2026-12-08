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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p1_b5_c4_hh7(self):
    # Dạng 16: Tính chất đường trung tuyến, đường cao, phân giác, trung trực trong tam giác cân
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_dinh = [('A', 'B', 'C', 'M'), ('P', 'Q', 'R', 'H'), ('D', 'E', 'F', 'I')]
        A, B, C, M = random.choice(bo_dinh)
        am = A + M
        bc = B + C
        bac = B + A + C

        du = ['$%s = %s$' % (am, bc)]
        da = random.choice(du)
        s = [
            '$%s \\perp %s$' % (am, bc),
            '$%s$ là tia phân giác của $\\widehat{%s}$' % (am, bac),
            'Đường thẳng $%s$ là đường trung trực của đoạn thẳng $%s$' % (am, bc)
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        noidungcauhoi = ('''Cho tam giác $%s%s%s$ cân tại $%s$ có $%s$ là đường trung tuyến ($%s \\in %s$). Khẳng định nào sau đây là \\textbf{sai}?
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (%s) at (0,0);
\\coordinate (%s) at (3.6,0);
\\coordinate (%s) at (1.8,2.8);
\\coordinate (%s) at (1.8,0);
\\draw[line width=1pt] (%s)--(%s)--(%s)--cycle;
\\draw[line width=1pt] (%s)--(%s);
\\draw[line width=1pt] (0.8,1.4)--(1.0,1.3) (2.6,1.3)--(2.8,1.4);
\\draw[line width=1pt] (0.9,0.1)--(0.9,-0.1) (2.7,0.1)--(2.7,-0.1);
\\fill (%s) circle (1pt) node[left] {$%s$};
\\fill (%s) circle (1pt) node[right] {$%s$};
\\fill (%s) circle (1pt) node[above] {$%s$};
\\fill (%s) circle (1pt) node[below] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (A, B, C, A, am, M, bc, B, C, A, M, B, C, A, A, M, B, B, C, C, A, A, M, M))

        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        loigiai = ('''Xét hai tam giác $%s%s%s$ và $%s%s%s$ có:\\\\*
- $%s%s = %s%s$ (vì tam giác $%s%s%s$ cân tại $%s$);\\\\*
- $%s%s = %s%s$ (vì $%s$ là trung điểm của đoạn thẳng $%s$);\\\\*
- $%s$ là cạnh chung.\\\\*
Suy ra $\\triangle %s%s%s = \\triangle %s%s%s$ (c.c.c).\\\\*
Do đó $\\widehat{%s%s%s} = \\widehat{%s%s%s}$ (hai góc tương ứng), nên $%s$ là tia phân giác của $\\widehat{%s}$.\\\\*
Lại có $\\widehat{%s%s%s} = \\widehat{%s%s%s}$ và $\\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^\\circ$ nên $\\widehat{%s%s%s} = \\widehat{%s%s%s} = 90^\\circ$, suy ra $%s \\perp %s$ tại trung điểm $%s$ của $%s$. Vậy đường thẳng $%s$ là đường trung trực của $%s$.\\\\*
Chỉ có khẳng định $%s = %s$ là không luôn đúng, nên đây là khẳng định sai.'''
                   % (A, B, M, A, C, M, A, B, A, C, A, B, C, A, M, B, M, C, M, bc, am,
                      A, B, M, A, C, M, B, A, M, C, A, M, am, bac,
                      A, M, B, A, M, C, A, M, B, A, M, C, A, M, B, A, M, C, am, bc, M, bc, am, bc,
                      am, bc))
    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
