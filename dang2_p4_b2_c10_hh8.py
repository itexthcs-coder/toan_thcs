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

# Dạng 2: Tính đường chéo đáy, diện tích đáy và thể tích từ cạnh bên và chiều cao
def bt_dang2_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Tam giác vuông SOM có SO = h, OM = nửa đường chéo đáy, SM = b
        bo_ba = [(15, 8, 17), (12, 5, 13), (8, 6, 10), (24, 7, 25), (20, 15, 25)]
        h_0, half_diag_0, b_0 = random.choice(bo_ba)
        k = random.choice([1, 2])
        h = h_0 * k
        half_diag = half_diag_0 * k
        b = b_0 * k
        diag = 2 * half_diag
        # Diện tích hình vuông = 1/2 * diag^2
        S_day = (diag * diag) // 2
        V = Rational(S_day * h, 3)
        str_V = str(V) if V.q == 1 else '\\dfrac{%s}{%s}' % (V.p, V.q)
        
        noidungcauhoi = ('''Một hình chóp tứ giác đều $S.MNPQ$ có độ dài cạnh bên bằng $%s\\text{ cm}$ và chiều cao bằng $%s\\text{ cm}$. Tính độ dài đường chéo của mặt đáy $MNPQ$, từ đó suy ra diện tích đáy và thể tích của hình chóp.
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (0,0);
\\coordinate (N) at (-1.5,-1.5);
\\coordinate (P) at (2.8,-1.5);
\\coordinate (Q) at (4.3,0);
\\coordinate (O) at ($(M)!0.5!(P)$);
\\coordinate (S) at ($(O)+(0,3.6)$);
\\coordinate (H) at ($(P)!0.5!(Q)$);
\\draw[line width=1pt] (S)--(N)--(P)--(Q)--cycle (S)--(P) (S)--(H);
\\draw[line width=1pt, dashed] (N)--(M)--(Q) (M)--(P) (N)--(Q) (S)--(M) (S)--(O) (O)--(H);
\\fill (M) circle (1pt) node[above left] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\fill (P) circle (1pt) node[below right] {$P$};
\\fill (Q) circle (1pt) node[right] {$Q$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below right] {$H$};
\\end{tikzpicture}
\\end{center}'''
                         % (b, h))
        
        loigiai = ('''Gọi $O$ là giao điểm hai đường chéo $MP$ và $NQ$ của hình vuông đáy $MNPQ$. Vì $S.MNPQ$ là hình chóp tứ giác đều nên $SO$ là đường cao và $SO \\perp OM$.\\
- Xét tam giác $SOM$ vuông tại $O$, áp dụng định lí Pythagore ta có:\\
$SO^2 + OM^2 = SM^2 \\Rightarrow OM^2 = SM^2 - SO^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $OM = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Vì $O$ là trung điểm của đường chéo $MP$ nên độ dài đường chéo của mặt đáy $MNPQ$ là:\\
$MP = 2 \\cdot OM = 2 \\cdot %s = %s\\text{ (cm)}$.\\
- Hình vuông $MNPQ$ có hai đường chéo vuông góc với nhau và bằng $%s\\text{ cm}$ nên diện tích mặt đáy là:\\
$S = \\dfrac{1}{2} \\cdot MP \\cdot NQ = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều $S.MNPQ$ là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
Vậy đường chéo đáy bằng $%s\\text{ cm}$, diện tích đáy bằng $%s\\text{ cm}^2$ và thể tích hình chóp bằng $%s\\text{ cm}^3$.'''
                   % (b, h, b**2, h**2, half_diag**2, half_diag**2, half_diag, half_diag, diag, diag, diag, diag, S_day, S_day, h, str_V, diag, S_day, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
