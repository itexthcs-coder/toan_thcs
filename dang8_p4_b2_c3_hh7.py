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

def bt_dang8_p4_b2_c3_hh7(self):
    # Dạng 8: Ba đường thẳng cắt một cát tuyến và tính chất bắc cầu
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_A = random.choice([110, 115, 120, 125, 130, 135])
        ang_C = 180 - ang_A
        
        noidungcauhoi = ('''Cho ba đường thẳng $xx'$, $yy'$, $zz'$ cùng cắt đường thẳng $tt'$ lần lượt tại $A, B, C$ (điểm $B$ nằm giữa $A$ và $C$, các tia $Ax, By, Cz$ nằm cùng một phía đối với đường thẳng $tt'$). Số đo các góc cho trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$\\widehat{xAt}$ & $\\widehat{yBt'}$ & $\\widehat{zCt}$ \\\\
\\hline
$%s^{\\circ}$ & $%s^{\\circ}$ & $%s^{\\circ}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Chứng minh rằng ba đường thẳng $xx'$, $yy'$, $zz'$ đôi một song song với nhau.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.8,3.2);
\\coordinate (B) at (2.3,1.9);
\\coordinate (C) at (1.8,0.6);
\\draw[line width=1pt] (0.5,3.2) node[left] {$x$} -- (5.0,3.2) node[right] {$x'$};
\\draw[line width=1pt] (0.5,1.9) node[left] {$y$} -- (5.0,1.9) node[right] {$y'$};
\\draw[line width=1pt] (0.5,0.6) node[left] {$z$} -- (5.0,0.6) node[right] {$z'$};
\\draw[line width=1pt] (3.2,4.2) node[above] {$t$} -- (1.4,-0.4) node[below] {$t'$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\fill (C) circle (1pt) node[above left] {$C$};
\\end{tikzpicture}
\\end{center}''' % (ang_A, ang_A, ang_C))
        
        loigiai = ('''- Xét hai đường thẳng $xx'$ và $yy'$ bị cắt bởi đường thẳng $tt'$:\\\\
Ta có $\\widehat{xAB}$ và $\\widehat{xAt}$ là hai góc kề bù nên:\\\\
$\\widehat{xAB} = 180^{\\circ} - \\widehat{xAt} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Ta có $\\widehat{y'Bt'}$ và $\\widehat{yBt'}$ là hai góc kề bù nên:\\\\
$\\widehat{y'Bt'} = 180^{\\circ} - \\widehat{yBt'} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Mặt khác, $\\widehat{x'At}$ đối đỉnh với $\\widehat{xAB}$ nên $\\widehat{x'At} = %s^{\\circ}$.\\\\
Do đó $\\widehat{x'At} = \\widehat{y'Bt'} = %s^{\\circ}$, mà hai góc này ở vị trí đồng vị nên $xx' // yy'$.\\\\
- Xét hai đường thẳng $xx'$ và $zz'$ bị cắt bởi đường thẳng $tt'$:\\\\
Ta có $\\widehat{xAC} = 180^{\\circ} - \\widehat{xAt} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Suy ra $\\widehat{xAC} = \\widehat{zCt} = %s^{\\circ}$. Mà hai góc này ở vị trí đồng vị nên $xx' // zz'$.\\\\
- Vì $yy' // xx'$ và $zz' // xx'$ nên $yy' // zz'$.\\\\
Vậy ba đường thẳng $xx'$, $yy'$, $zz'$ đôi một song song với nhau.'''
                   % (ang_A, ang_C, ang_A, ang_C, ang_C, ang_C, ang_A, ang_C, ang_C))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
