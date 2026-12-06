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

def bt_dang4_p4_b2_c3_hh7(self):
    # Dạng 4: Hiệu và tỉ số của cặp góc trong cùng phía
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        pairs = [(11, 7, 40), (13, 5, 80), (7, 5, 30), (11, 4, 84), (10, 8, 20)]
        p, q, diff = random.choice(pairs)
        ang1 = 180 * p // (p + q)
        ang2 = 180 * q // (p + q)
        
        noidungcauhoi = ('''Đường thẳng $xy$ cắt hai đường thẳng $mn$ và $pq$ lần lượt tại $A$ và $B$. Biết rằng cặp góc trong cùng phía $\\widehat{mAB}$ và $\\widehat{pBA}$ thỏa mãn hiệu số đo và tỉ số cho trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|}
\\hline
Hiệu số đo góc & Tỉ số giữa hai góc \\\\
\\hline
$\\widehat{mAB} - \\widehat{pBA} = %s^{\\circ}$ & $\\dfrac{\\widehat{mAB}}{\\widehat{pBA}} = \\dfrac{%s}{%s}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Chứng minh rằng $mn // pq$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.2,2.5);
\\coordinate (B) at (3.2,0.8);
\\draw[line width=1pt] (0,2.5) node[left] {$m$} -- (5.5,2.5) node[right] {$n$};
\\draw[line width=1pt] (0,0.8) node[left] {$p$} -- (5.5,0.8) node[right] {$q$};
\\draw[line width=1pt] (1.6,3.5) node[left] {$x$} -- (3.8,0) node[right] {$y$};
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\end{tikzpicture}
\\end{center}''' % (diff, p, q))
        
        sub_pq = p - q
        unit_val = diff // sub_pq
        
        loigiai = ('''Từ tỉ số $\\dfrac{\\widehat{mAB}}{\\widehat{pBA}} = \\dfrac{%s}{%s}$, áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{\\widehat{mAB}}{%s} = \\dfrac{\\widehat{pBA}}{%s} = \\dfrac{\\widehat{mAB} - \\widehat{pBA}}{%s - %s} = \\dfrac{%s^{\\circ}}{%s} = %s^{\\circ}$.\\\\
Suy ra:\\\\
$\\widehat{mAB} = %s \\cdot %s^{\\circ} = %s^{\\circ}$;\\\\
$\\widehat{pBA} = %s \\cdot %s^{\\circ} = %s^{\\circ}$.\\\\
Ta có góc $\\widehat{nAB}$ và góc $\\widehat{mAB}$ là hai góc kề bù nên:\\\\
$\\widehat{nAB} = 180^{\\circ} - \\widehat{mAB} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
So sánh hai góc $\\widehat{nAB}$ và $\\widehat{pBA}$, ta thấy $\\widehat{nAB} = \\widehat{pBA} = %s^{\\circ}$.\\\\
Mà hai góc này ở vị trí so le trong đối với hai đường thẳng $mn$ và $pq$ bị cắt bởi đường thẳng $xy$.\\\\
Vậy $mn // pq$ (dấu hiệu nhận biết hai đường thẳng song song).'''
                   % (p, q, p, q, p, q, diff, sub_pq, unit_val, p, unit_val, ang1, q, unit_val, ang2, ang1, ang2, ang2))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
