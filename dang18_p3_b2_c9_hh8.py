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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def format_vn(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d, 'f').rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang18_p3_b2_c9_hh8(self):
    # Dạng 18 (Ứng dụng thực tế): Tính độ dài thanh chống cầu thang nhờ hai tam giác vuông đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_thang = [
            (48, 36, 60, 24, 32),
            (36, 48, 60, 32, 24),
            (24, 32, 40, 16, 12),
            (32, 24, 40, 12, 16),
            (60, 45, 75, 30, 40),
            (45, 60, 75, 40, 30)
        ]
        oa_dm, ob_dm, ab_dm, bm_dm, mn_dm = random.choice(bo_thang)
        oa_str = format_vn(oa_dm / 10)
        ob_str = format_vn(ob_dm / 10)
        ab_str = format_vn(ab_dm / 10)
        bm_str = format_vn(bm_dm / 10)
        mn_str = format_vn(mn_dm / 10)

        noidungcauhoi = ('''Một cầu thang thẳng tựa vào bức tường thẳng đứng tại điểm $A$ cách mặt đất $OA = %s\\text{ m}$ và chân cầu thang đặt trên mặt đất tại điểm $B$ cách chân tường $O$ một khoảng $OB = %s\\text{ m}$. Để tăng độ vững chắc, người thợ lắp thêm một thanh chống $MN$ vuông góc với thân cầu thang $AB$ ($M$ nằm trên $AB$ cách chân cầu thang $B$ một đoạn $BM = %s\\text{ m}$, $N$ nằm trên mặt đất đoạn $OB$) như hình vẽ. Tính độ dài thanh chống $MN$ (đơn vị: mét).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (O) at (0,0);
    \\coordinate (A) at (0,3.2);
    \\coordinate (B) at (4.2,0);
    \\coordinate (M) at ($(B)!0.42!(A)$);
    \\coordinate (N) at (2.0,0);
    \\draw[line width=1pt] (A)--(O)--(B)--cycle (M)--(N);
    \\fill (O) circle (1pt) node[below left] {$O$};
    \\fill (A) circle (1pt) node[above left] {$A$};
    \\fill (B) circle (1pt) node[below right] {$B$};
    \\fill (M) circle (1pt) node[above right] {$M$};
    \\fill (N) circle (1pt) node[below] {$N$};
\\end{tikzpicture}
\\end{center}'''
                         % (oa_str, ob_str, bm_str))

        dapan = '\\shortans[0]{$%s$}\n' % mn_str

        loigiai = ('''Vì bức tường thẳng đứng vuông góc với mặt đất nên $\\triangle AOB$ vuông tại $O$.\\\\
Áp dụng định lí Pythagore vào $\\triangle AOB$ vuông tại $O$, ta có:\\\\
$AB^2 = OA^2 + OB^2 = (%s)^2 + (%s)^2 = %s \\Rightarrow AB = %s\\text{ (m)}$.\\\\
Xét $\\triangle BMN$ và $\\triangle BOA$ có:\\\\
- $\\widehat{BMN} = \\widehat{BOA} = 90^\\circ$;\\\\
- $\\widehat{B}$ là góc chung.\\\\
Do đó $\\triangle BMN \\backsim \\triangle BOA$ (góc -- góc).\\\\
Suy ra $\\dfrac{MN}{OA} = \\dfrac{BM}{BO}$.\\\\
Vậy độ dài thanh chống $MN$ là:\\\\
$MN = \\dfrac{OA \\cdot BM}{BO} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.'''
                   % (oa_str, ob_str, format_vn((oa_dm ** 2 + ob_dm ** 2) / 100), ab_str,
                      oa_str, bm_str, ob_str, mn_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
