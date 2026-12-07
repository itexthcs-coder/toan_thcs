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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang5_p1_b4_c9_hh8(self):
    # Dạng 5: Kiểm tra điều kiện đồng dạng theo trường hợp đặc biệt (cạnh huyền - cạnh góc vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_pythagore = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10)]
        ab, ac, bc = random.choice(bo_pythagore)
        
        # Tam giác đúng tỉ lệ 1/2 hoặc 2
        de_dung, ef_dung = ab * 2, bc * 2
        da_dung = '$\\triangle MNP$ vuông tại $M$ có $MN = %s\\text{ cm}, NP = %s\\text{ cm}$' % (de_dung, ef_dung)
        
        # Các phương án nhiễu: nhầm cạnh huyền thành cạnh góc vuông, hoặc sai tỉ lệ
        s = [
            '$\\triangle DEF$ vuông tại $D$ có $DE = %s\\text{ cm}, DF = %s\\text{ cm}$' % (ab * 2, bc * 2),
            '$\\triangle HIK$ vuông tại $H$ có $HI = %s\\text{ cm}, HK = %s\\text{ cm}$' % (ab, bc),
            '$\\triangle XYZ$ vuông tại $X$ có $XY = %s\\text{ cm}, YZ = %s\\text{ cm}$' % (ab * 3, bc * 2),
            '$\\triangle PQR$ vuông tại $P$ có $PQ = %s\\text{ cm}, QR = %s\\text{ cm}$' % (ab + 2, bc + 2)
        ]
        
        du = [da_dung]
        da = random.choice(du)
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_tikz = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (0,2.2);
\\coordinate (C) at (3,0);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\path (A)--(B) node[midway, left] {$%s$};
\\path (B)--(C) node[midway, above right] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (ab, bc)
        
        noidungcauhoi = ('''Cho $\\triangle ABC$ vuông tại $A$ có cạnh góc vuông $AB = %s\\text{ cm}$ và cạnh huyền $BC = %s\\text{ cm}$. Tam giác vuông nào dưới đây đồng dạng với $\\triangle ABC$?
%s''' % (ab, bc, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\triangle MNP$ vuông tại $M$ có cạnh góc vuông $MN = %s\\text{ cm}$ và cạnh huyền $NP = %s\\text{ cm}$.\\
Ta lập tỉ số giữa cạnh huyền và một cạnh góc vuông tương ứng của hai tam giác:\\
$$\\frac{NP}{BC} = \\frac{%s}{%s} = 2 \\quad \\text{và} \\quad \\frac{MN}{AB} = \\frac{%s}{%s} = 2.$$\\
Suy ra $\\frac{NP}{BC} = \\frac{MN}{AB}$.\\
Theo định lí về trường hợp đồng dạng đặc biệt của hai tam giác vuông (cạnh huyền và một cạnh góc vuông tỉ lệ), ta có $\\triangle MNP \\backsim \\triangle ABC$.\\
Lưu ý ở các phương án khác, số đo $%s\\text{ cm}$ lại gán cho cạnh góc vuông (không phải cạnh huyền) hoặc tỉ số không bằng nhau nên không đồng dạng.'''
                   % (de_dung, ef_dung, ef_dung, bc, de_dung, ab, ef_dung))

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
