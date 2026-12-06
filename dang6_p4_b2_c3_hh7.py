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

def bt_dang6_p4_b2_c3_hh7(self):
    # Dạng 6: Tứ giác và chứng minh hai cặp cạnh đối song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_A = random.choice([100, 105, 110, 115, 120])
        ang_B = 180 - ang_A
        ang_C = ang_A
        ang_D = 360 - (ang_A + ang_B + ang_C)
        ang_xDC = 180 - ang_D
        
        noidungcauhoi = ('''Cho tứ giác $ABCD$ có $\\widehat{A} = %s^{\\circ}$, $\\widehat{B} = %s^{\\circ}$, $\\widehat{C} = %s^{\\circ}$. Gọi $Dx$ là tia đối của tia $DA$. Hãy tính số đo góc $\\widehat{xDC}$ và chứng minh rằng tứ giác $ABCD$ có hai cặp cạnh đối song song với nhau.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (D) at (0,0);
\\coordinate (C) at (4,0);
\\coordinate (A) at (1.2,2.2);
\\coordinate (B) at (5.2,2.2);
\\coordinate (x) at (-0.8,-1.47);
\\draw[line width=1pt] (x)--(D)--(C)--(B)--(A)--(D);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[left] {$D$};
\\fill (x) circle (1pt) node[left] {$x$};
\\end{tikzpicture}
\\end{center}''' % (ang_A, ang_B, ang_C))
        
        sum_ABC = ang_A + ang_B + ang_C
        
        loigiai = ('''Xét tứ giác $ABCD$, theo định lí tổng bốn góc của một tứ giác bằng $360^{\\circ}$, ta có:\\\\
$\\widehat{A} + \\widehat{B} + \\widehat{C} + \\widehat{ADC} = 360^{\\circ}$\\\\
$\\Rightarrow \\widehat{ADC} = 360^{\\circ} - (%s^{\\circ} + %s^{\\circ} + %s^{\\circ}) = 360^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Vì $Dx$ là tia đối của tia $DA$ nên hai góc $\\widehat{xDC}$ và $\\widehat{ADC}$ là hai góc kề bù:\\\\
$\\widehat{xDC} + \\widehat{ADC} = 180^{\\circ} \\Rightarrow \\widehat{xDC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Chứng minh hai cặp cạnh đối song song:\\\\
- Ta có $\\widehat{xDC} = \\widehat{A} = %s^{\\circ}$. Mà hai góc này ở vị trí đồng vị đối với hai đường thẳng $AB$ và $DC$ bị cắt bởi đường thẳng $AD$. Suy ra $AB // DC$.\\\\
- Ta có $\\widehat{xDC} = \\widehat{C} = %s^{\\circ}$. Mà hai góc này ở vị trí so le trong đối với hai đường thẳng $AD$ và $BC$ bị cắt bởi đường thẳng $DC$. Suy ra $AD // BC$.\\\\
Vậy tứ giác $ABCD$ có hai cặp cạnh đối song song ($AB // DC$ và $AD // BC$).'''
                   % (ang_A, ang_B, ang_C, sum_ABC, ang_D, ang_D, ang_xDC, ang_xDC, ang_xDC))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
