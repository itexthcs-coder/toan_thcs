# -*- coding: utf-8 -*-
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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang12_p4_b2_c3_hh7(self):
    # Dạng 12: Chứng minh vuông góc gián tiếp qua dấu hiệu song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_dv = random.choice([55, 60, 65, 70, 75, 80])
        
        noidungcauhoi = ('''Cho hai đường thẳng $a$ và $b$ cắt đường thẳng $c$ tại $M$ và $N$ tạo thành cặp góc đồng vị bằng nhau và bằng $%s^{\\circ}$. Đường thẳng $d$ đi qua điểm $P$ trên $a$, cắt $b$ tại $Q$ sao cho $\\widehat{aPQ} = 90^{\\circ}$. Tính số đo góc tạo bởi đường thẳng $d$ và đường thẳng $b$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (1.5,2.5);
\\coordinate (N) at (2.3,0.8);
\\coordinate (P) at (4.0,2.5);
\\coordinate (Q) at (4.0,0.8);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.0,3.5)--(2.8,-0.2) node[right] {$c$};
\\draw[line width=1pt] (4.0,3.5)--(4.0,-0.2) node[right] {$d$};
\\draw[line width=1pt] (4.0,2.25)--(3.75,2.25)--(3.75,2.5);
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\fill (P) circle (1pt) node[above right] {$P$};
\\fill (Q) circle (1pt) node[below right] {$Q$};
\\end{tikzpicture}
\\end{center}''' % (ang_dv))
        
        loigiai = ('''Vì đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ tại $M$ và $N$ tạo thành một cặp góc đồng vị bằng nhau (cùng bằng $%s^{\\circ}$) nên theo dấu hiệu nhận biết hai đường thẳng song song, ta có $a // b$.\\\\
Xét hai đường thẳng song song $a$ và $b$ bị cắt bởi đường thẳng $d$ tại $P$ và $Q$:\\\\
Vì $a // b$ nên cặp góc so le trong tạo bởi $d$ với $a$ và $b$ bằng nhau (hoặc cặp góc đồng vị bằng nhau).\\\\
Cụ thể, góc $\\widehat{PQB}$ (nằm phía đối diện với tia $Pa$ qua cát tuyến $d$) ở vị trí so le trong với góc $\\widehat{aPQ}$ nên:\\\\
$\\widehat{PQB} = \\widehat{aPQ} = 90^{\\circ}$.\\\\
Do đó $d \\perp b$ tại $Q$.\\\\
Vậy số đo góc tạo bởi đường thẳng $d$ và đường thẳng $b$ bằng $90^{\\circ}$.'''
                   % (ang_dv))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
