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


def bt_dang1_p1_b4_c9_hh8(self):
    # Dạng 1: Nhận diện phát biểu đúng về trường hợp đồng dạng (góc nhọn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_tam_giac = [
            ('ABC', 'A', 'B', 'C', 'DEF', 'D', 'E', 'F'),
            ('MNP', 'M', 'N', 'P', 'IHK', 'I', 'H', 'K'),
            ('ABC', 'A', 'C', 'B', 'MNP', 'M', 'P', 'N'),
            ('HIK', 'H', 'I', 'K', 'XYZ', 'X', 'Y', 'Z')
        ]
        tg1, v1, g1a, g1b, tg2, v2, g2a, g2b = random.choice(bo_tam_giac)
        
        da_dung = '$\\widehat{%s} = \\widehat{%s}$' % (g1a, g2a)
        s = [
            '$%s%s = %s%s$' % (v1, g1a, v2, g2a),
            '$%s%s = %s%s$' % (g1a, g1b, g2a, g2b),
            '$\\widehat{%s} + \\widehat{%s} = 90^\\circ$' % (g1a, g2a),
            '$%s%s = %s%s$' % (v1, g1b, v2, g2b)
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
\\coordinate (A1) at (0,0);
\\coordinate (B1) at (0,2.2);
\\coordinate (C1) at (3.2,0);
\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;
\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
\\fill (A1) circle (1pt) node[below left] {$%s$};
\\fill (B1) circle (1pt) node[above left] {$%s$};
\\fill (C1) circle (1pt) node[below right] {$%s$};
\\coordinate (A2) at (4.5,0);
\\coordinate (B2) at (4.5,1.65);
\\coordinate (C2) at (6.9,0);
\\draw[line width=1pt] (A2)--(B2)--(C2)--cycle;
\\draw[line width=1pt] (4.5,0.25)--(4.75,0.25)--(4.75,0);
\\fill (A2) circle (1pt) node[below left] {$%s$};
\\fill (B2) circle (1pt) node[above left] {$%s$};
\\fill (C2) circle (1pt) node[below right] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (v1, g1a, g1b, v2, g2a, g2b)
        
        noidungcauhoi = ('''Cho $\\triangle %s$ vuông tại $%s$ và $\\triangle %s$ vuông tại $%s$. Điều kiện nào sau đây giúp ta kết luận ngay $\\triangle %s \\backsim \\triangle %s$?
%s''' % (tg1, v1, tg2, v2, tg1, tg2, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Theo định lí 1 về trường hợp đồng dạng của hai tam giác vuông: Nếu một góc nhọn của tam giác vuông này bằng một góc nhọn của tam giác vuông kia thì hai tam giác vuông đó đồng dạng với nhau.\\
Xét $\\triangle %s$ vuông tại $%s$ và $\\triangle %s$ vuông tại $%s$, nếu có $\\widehat{%s} = \\widehat{%s}$ thì $\\triangle %s \\backsim \\triangle %s$ (góc nhọn).\\
Các điều kiện về một cặp cạnh bằng nhau hoặc tổng hai góc nhọn bằng $90^\\circ$ không đủ để kết luận hai tam giác vuông đồng dạng.'''
                   % (tg1, v1, tg2, v2, g1a, g2a, tg1, tg2))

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
