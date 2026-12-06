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

def bt_dang7_p4_b2_c3_hh7(self):
    # Dạng 7: Dựng hình tổng hợp với điều kiện vuông góc và độ dài
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ab_len = random.choice([4, 5, 6, 7])
        ad_len = random.choice([2, 3, 4])
        
        noidungcauhoi = ('''Cho đoạn thẳng $AB = %s\\text{ cm}$. Hãy trình bày cách vẽ hình bằng thước thẳng và êke để xác định hai điểm $C, D$ nằm cùng một nửa mặt phẳng bờ $AB$ sao cho $AD \\perp AB$, $BC \\perp AB$ và $AD = BC = %s\\text{ cm}$. Giải thích vì sao $AD // BC$ và $CD // AB$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4,0);
\\coordinate (D) at (0,2.5);
\\coordinate (C) at (4,2.5);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
\\draw[line width=1pt] (4,0.25)--(3.75,0.25)--(3.75,0);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\fill (C) circle (1pt) node[above right] {$C$};
\\fill (D) circle (1pt) node[above left] {$D$};
\\end{tikzpicture}
\\end{center}''' % (ab_len, ad_len))
        
        loigiai = ('''1. Cách vẽ hình:\\\\
- Bước 1: Dùng thước thẳng có chia khoảng vẽ đoạn thẳng $AB = %s\\text{ cm}$.\\\\
- Bước 2: Đặt đỉnh góc vuông của êke trùng với điểm $A$, một cạnh góc vuông của êke nằm trên tia $AB$. Vẽ tia $Ax$ theo cạnh góc vuông còn lại của êke. Trên tia $Ax$ lấy điểm $D$ sao cho $AD = %s\\text{ cm}$.\\\\
- Bước 3: Tương tự, đặt đỉnh góc vuông của êke trùng với điểm $B$, một cạnh góc vuông nằm trên tia $BA$, vẽ tia $By$ nằm cùng nửa mặt phẳng bờ $AB$ với tia $Ax$. Trên tia $By$ lấy điểm $C$ sao cho $BC = %s\\text{ cm}$. Nối $C$ và $D$.\\\\
2. Giải thích tính chất song song:\\\\
- Vì $AD \\perp AB$ và $BC \\perp AB$ nên hai đường thẳng phân biệt $AD$ và $BC$ cùng vuông góc với đường thẳng thứ ba là $AB$. Theo nhận xét về dấu hiệu nhận biết hai đường thẳng song song, ta suy ra $AD // BC$.\\\\
- Xét hai tam giác vuông $\\triangle DAB$ và $\\triangle CBA$ có: $AD = BC = %s\\text{ cm}$, $\\widehat{DAB} = \\widehat{CBA} = 90^{\\circ}$, cạnh $AB$ chung. Do đó $\\triangle DAB = \\triangle CBA$ (c.g.c), suy ra $BD = AC$ và $\\widehat{DBA} = \\widehat{CAB}$.\\\\
- Tương tự, $\\triangle ADC = \\triangle BCD$ (c.g.c) suy ra $\\widehat{ADC} = \\widehat{BCD}$. Mặt khác tổng bốn góc của tứ giác $ABCD$ bằng $360^{\\circ}$ nên $\\widehat{ADC} + \\widehat{BCD} = 360^{\\circ} - (90^{\\circ} + 90^{\\circ}) = 180^{\\circ} \\Rightarrow \\widehat{ADC} = \\widehat{BCD} = 90^{\\circ}$.\\\\
- Khi đó $CD \\perp AD$ và $AB \\perp AD$ nên $CD // AB$ (cùng vuông góc với $AD$).'''
                   % (ab_len, ad_len, ad_len, ad_len))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
