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

# Dạng 12: Tính thể tích phần hình chóp cụt khi cắt hình chóp bởi mặt phẳng song song đáy
def bt_dang12_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.choice([8, 10, 12, 14, 16])
        h = random.choice([12, 18, 24])
        a_nho = a // 2
        h_nho = h // 2
        
        S_lon = a**2
        V_lon = (S_lon * h) // 3
        S_nho = a_nho**2
        V_nho = (S_nho * h_nho) // 3
        V_cut = V_lon - V_nho
        
        noidungcauhoi = ('''Một hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $%s\\text{ cm}$ và chiều cao bằng $%s\\text{ cm}$. Người ta cắt hình chóp bởi một mặt phẳng song song với đáy đi qua trung điểm $O'$ của đường cao $SO$, chia hình chóp thành một hình chóp tứ giác đều nhỏ $S.A'B'C'D'$ ở trên và một phần hình chóp cụt ở dưới. Biết cạnh đáy của hình chóp nhỏ bằng một nửa cạnh đáy ban đầu, hãy tính thể tích của phần hình chóp cụt ở phía dưới.
\\begin{center}
\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.6,-1.4);
\\coordinate (C) at (3.0,-1.4);
\\coordinate (D) at (4.6,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S) at ($(O)+(0,4.0)$);
\\coordinate (A1) at ($(S)!0.5!(A)$);
\\coordinate (B1) at ($(S)!0.5!(B)$);
\\coordinate (C1) at ($(S)!0.5!(C)$);
\\coordinate (D1) at ($(S)!0.5!(D)$);
\\coordinate (O1) at ($(S)!0.5!(O)$);
\\draw[line width=1pt] (S)--(B)--(C)--(D)--cycle (S)--(C) (B1)--(C1)--(D1);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(C) (B)--(D) (S)--(A) (S)--(O) (B1)--(A1)--(D1);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (A1) circle (1pt) node[left] {$A'$};
\\fill (B1) circle (1pt) node[left] {$B'$};
\\fill (C1) circle (1pt) node[below right] {$C'$};
\\fill (D1) circle (1pt) node[right] {$D'$};
\\fill (O1) circle (1pt) node[right] {$O'$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, h))
        
        loigiai = ('''- Diện tích mặt đáy của hình chóp tứ giác đều ban đầu $S.ABCD$ là:\\
$S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều ban đầu $S.ABCD$ là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Vì mặt phẳng cắt đi qua trung điểm $O'$ của đường cao $SO$ nên hình chóp tứ giác đều nhỏ $S.A'B'C'D'$ ở phía trên có chiều cao là:\\
$h' = SO' = \\dfrac{SO}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Theo đề bài, cạnh đáy của hình chóp nhỏ bằng một nửa cạnh đáy ban đầu nên:\\
$a' = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Diện tích mặt đáy của hình chóp nhỏ $S.A'B'C'D'$ là:\\
$S' = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp nhỏ $S.A'B'C'D'$ là:\\
$V' = \\dfrac{1}{3} S' \\cdot h' = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Thể tích của phần hình chóp cụt ở phía dưới bằng hiệu thể tích của hình chóp ban đầu và hình chóp nhỏ:\\
$V_{\\text{cụt}} = V - V' = %s - %s = %s\\text{ (cm}^3\\text{)}$.\\
Vậy thể tích của phần hình chóp cụt ở phía dưới là $%s\\text{ cm}^3$.'''
                   % (a, S_lon, S_lon, h, V_lon, h, h_nho, a, a_nho, a_nho, S_nho, S_nho, h_nho, V_nho, V_lon, V_nho, V_cut, V_cut))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
