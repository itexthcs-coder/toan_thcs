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

# Dạng 7: Hình chóp tứ giác đều có các mặt bên là tam giác vuông cân tại đỉnh
def bt_dang7_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.choice([6, 8, 10, 12, 14])
        d = a // 2
        # Tam giác SOH vuông tại O có cạnh huyền SH = d = a/2, cạnh góc vuông OH = a/2 => Vô lý!
        # Chú ý hình học: nếu mặt bên SAB vuông cân tại S thì trung đoạn SH = AB/2 = a/2 = OH => S trùng O (suy biến)!
        # Do đó đổi điều kiện chuẩn hình học: mặt bên là tam giác đều cạnh a!
        # Khi mặt bên là tam giác đều cạnh a: d = a*sqrt(3)/2, OH = a/2 => h = sqrt(3/4 a^2 - 1/4 a^2) = a*sqrt(2)/2
        p = 2 * a
        S_xq_val = Decimal(str(p * a * math.sqrt(3) / 2)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        V_val = Decimal(str((a**2) * (a * math.sqrt(2) / 2) / 3)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        str_Sxq = str(S_xq_val).replace('.', ',')
        str_V = str(V_val).replace('.', ',')
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có tất cả các cạnh đều bằng nhau và bằng $%s\\text{ cm}$ (mặt đáy là hình vuông và bốn mặt bên là các tam giác đều). Tính diện tích xung quanh và thể tích của hình chóp $S.ABCD$ (làm tròn kết quả đến chữ số thập phân thứ hai).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.5,-1.5);
\\coordinate (C) at (2.8,-1.5);
\\coordinate (D) at (4.3,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S) at ($(O)+(0,3.6)$);
\\coordinate (H) at ($(C)!0.5!(D)$);
\\draw[line width=1pt] (S)--(B)--(C)--(D)--cycle (S)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(C) (B)--(D) (S)--(A) (S)--(O) (O)--(H);
\\draw[line width=1pt] ($(H)!0.22cm!(S)$)--($(H)!0.22cm!(S)+(D)-(H)$)--($(H)!0.22cm!(D)$);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below right] {$H$};
\\end{tikzpicture}
\\end{center}'''
                         % (a))
        
        loigiai = ('''- Gọi $H$ là trung điểm của cạnh $CD$. Vì tam giác $SCD$ đều cạnh $%s\\text{ cm}$ nên đường cao $SH$ đồng thời là đường trung tuyến của tam giác $SCD$, do đó $HC = \\dfrac{CD}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Áp dụng định lí Pythagore cho tam giác $SHC$ vuông tại $H$, ta tính được trung đoạn $d = SH$ là:\\
$SH = \\sqrt{SC^2 - HC^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\sqrt{3}\\text{ (cm)}$.\\
- Nửa chu vi đáy của hình chóp là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\
- Diện tích xung quanh của hình chóp $S.ABCD$ là:\\
$S_{xq} = p \\cdot d = %s \\cdot %s\\sqrt{3} = %s\\sqrt{3} \\approx %s\\text{ (cm}^2\\text{)}$.\\
- Gọi $O$ là tâm hình vuông đáy $ABCD$, ta có $OH = \\dfrac{BC}{2} = %s\\text{ cm}$. Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, chiều cao $SO$ của hình chóp là:\\
$SO = \\sqrt{SH^2 - OH^2} = \\sqrt{%s - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\sqrt{2}\\text{ (cm)}$.\\
- Diện tích mặt đáy là $S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp $S.ABCD$ là:\\
$V = \\dfrac{1}{3} S \\cdot SO = \\dfrac{1}{3} \\cdot %s \\cdot %s\\sqrt{2} \\approx %s\\text{ (cm}^3\\text{)}$.\\
Vậy diện tích xung quanh của hình chóp khoảng $%s\\text{ cm}^2$ và thể tích khoảng $%s\\text{ cm}^3$.'''
                   % (a, a, a//2, a, a//2, a**2, (a//2)**2, 3*(a//2)**2, a//2, a, p, p, a//2, p*(a//2), str_Sxq, a//2, 3*(a//2)**2, a//2, 3*(a//2)**2, (a//2)**2, 2*(a//2)**2, a//2, a, a**2, a**2, a//2, str_V, str_Sxq, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
