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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p3_b5_c4_hh7(self):
    # Dạng 1: Tìm độ dài đoạn thẳng qua giao điểm hai đường trung trực của hai cạnh tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            ac = random.randint(6, 15)
            bc = random.randint(6, 15)
            ab = random.randint(6, 15)
            if ab + ac > bc and ab + bc > ac and ac + bc > ab and ab != ac:
                break
        chu_vi_abc = ab + ac + bc
        chu_vi_amn = bc

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có chu vi bằng $%s\\text{ cm}$. Gọi $d_1$ là đường trung trực của cạnh $AB$ cắt cạnh $BC$ tại $M$, $d_2$ là đường trung trực của cạnh $AC$ cắt cạnh $BC$ tại $N$ (biết điểm $M$ nằm giữa $B$ và $N$). Tính độ dài đoạn thẳng $AB$ (đơn vị: $\\text{cm}$), biết $AC = %s\\text{ cm}$ và chu vi tam giác $AMN$ bằng $%s\\text{ cm}$.
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (6,0);
\\coordinate (A) at (2.2,3.4);
\\coordinate (I) at ($(A)!0.5!(B)$);
\\coordinate (K) at ($(A)!0.5!(C)$);
\\coordinate (M) at (1.8,0);
\\coordinate (N) at (3.9,0);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M) (A)--(N);
\\draw[line width=1pt, dashed] (I)--(M) (K)--(N);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (M) circle (1pt) node[below] {$M$};
\\fill (N) circle (1pt) node[below] {$N$};
\\fill (I) circle (1pt) node[above left] {$I$};
\\fill (K) circle (1pt) node[above right] {$K$};
\\end{tikzpicture}
\\end{center}'''
            % (chu_vi_abc, ac, chu_vi_amn)
        )

        loigiai = (
            '''Vì điểm $M$ nằm trên đường trung trực $d_1$ của đoạn thẳng $AB$ nên $MA = MB$ (tính chất đường trung trực của đoạn thẳng).\\\\
Vì điểm $N$ nằm trên đường trung trực $d_2$ của đoạn thẳng $AC$ nên $NA = NC$ (tính chất đường trung trực của đoạn thẳng).\\\\
Chu vi tam giác $AMN$ là: $AM + MN + AN = BM + MN + NC$.\\\\
Vì điểm $M$ nằm giữa $B$ và $N$, điểm $N$ nằm giữa $M$ và $C$ nên $BM + MN + NC = BC$.\\\\
Suy ra $BC = %s\\text{ cm}$.\\\\
Mặt khác, chu vi tam giác $ABC$ bằng $%s\\text{ cm}$ nên $AB + AC + BC = %s$.\\\\
Do đó $AB = %s - AC - BC = %s - %s - %s = %s\\text{ cm}$.'''
            % (chu_vi_amn, chu_vi_abc, chu_vi_abc, chu_vi_abc, chu_vi_abc, ac, bc, ab)
        )

        dapan = '\\shortans[0]{$%s$}\n' % ab

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
