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

def bt_dang14_p4_b2_c3_hh7(self):
    # Dạng 14: Quy trình dựng hình thang bằng thước thẳng và êke
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        cd_len = random.choice([6, 7, 8, 9])
        ad_len = random.choice([3, 4])
        
        noidungcauhoi = ('''Chỉ sử dụng thước thẳng có chia khoảng và êke (có các góc $30^{\\circ}, 60^{\\circ}, 90^{\\circ}$), hãy mô tả quy trình dựng một hình thang $ABCD$ ($AB // CD$) với các kích thước và số đo góc cho trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Đáy lớn $CD$ & Cạnh bên $AD$ & Góc $\\widehat{D}$ & Góc $\\widehat{C}$ \\\\
\\hline
$%s\\text{ cm}$ & $%s\\text{ cm}$ & $60^{\\circ}$ & $30^{\\circ}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Giải thích cơ sở đảm bảo hai đáy song song.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (D) at (0,0);
\\coordinate (C) at (5.5,0);
\\coordinate (A) at (1.2,2.08);
\\coordinate (B) at (1.9,2.08);
\\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle;
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[below left] {$D$};
\\end{tikzpicture}
\\end{center}''' % (cd_len, ad_len))
        
        loigiai = ('''1. Quy trình dựng hình thang $ABCD$:\\\\
- Bước 1: Dùng thước thẳng vẽ đoạn thẳng $CD = %s\\text{ cm}$.\\\\
- Bước 2: Đặt đỉnh góc $60^{\\circ}$ của êke trùng với điểm $D$, một cạnh của góc $60^{\\circ}$ nằm trên tia $DC$. Vẽ tia $Dx$ theo cạnh còn lại của góc $60^{\\circ}$ để có $\\widehat{xDC} = 60^{\\circ}$. Trên tia $Dx$ lấy điểm $A$ sao cho $AD = %s\\text{ cm}$.\\\\
- Bước 3: Đặt đỉnh góc $30^{\\circ}$ của êke trùng với điểm $C$, một cạnh của góc $30^{\\circ}$ nằm trên tia $CD$. Vẽ tia $Cy$ nằm cùng nửa mặt phẳng bờ $CD$ với tia $Dx$ sao cho $\\widehat{yCD} = 30^{\\circ}$.\\\\
- Bước 4: Dùng góc $60^{\\circ}$ của êke đặt đỉnh trùng với điểm $A$, một cạnh nằm trên tia $AD$ (hướng về phía $D$), vẽ tia $Az$ nằm cùng phía với điểm $C$ đối với đường thẳng $AD$ sao cho $\\widehat{DAz} = 60^{\\circ}$ (so le trong với $\\widehat{ADC}$). Tia $Az$ cắt tia $Cy$ tại điểm $B$. Ta được hình thang $ABCD$ cần dựng.\\\\
2. Giải thích cơ sở hai đáy song song:\\\\
Theo cách vẽ ở Bước 4, đường thẳng $AD$ cắt hai đường thẳng $AB$ và $CD$ tạo thành cặp góc so le trong $\\widehat{DAB}$ và $\\widehat{ADC}$ bằng nhau và cùng bằng $60^{\\circ}$.\\\\
Theo dấu hiệu nhận biết hai đường thẳng song song, ta suy ra $AB // CD$. Do đó tứ giác $ABCD$ là hình thang.'''
                   % (cd_len, ad_len))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
