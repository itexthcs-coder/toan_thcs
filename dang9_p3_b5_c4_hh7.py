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

def bt_dang9_p3_b5_c4_hh7(self):
    # Dạng 9: Tính số đo góc trong tam giác cân được chia thành hai tam giác cân
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    if dang == '1':
        bc_len = random.randint(4, 14)
        ans = 72
        noidungcauhoi = (
            '''Cho tam giác $ABC$ cân tại $A$ có góc ở đỉnh $\\widehat{A}$ nhọn và cạnh đáy $BC = %s\\text{ cm}$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = BD = BC$. Tính số đo góc $\\widehat{ABC}$ (đơn vị: độ).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (3.2,0);
\\coordinate (A) at (1.6,4.92);
\\coordinate (D) at (2.21,3.04);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\end{tikzpicture}
\\end{center}'''
            % bc_len
        )

        loigiai = (
            '''Đặt $\\widehat{A} = x$.\\\\
Vì $AD = BD$ nên tam giác $ABD$ cân tại $D$, suy ra $\\widehat{ABD} = \\widehat{A} = x$.\\\\
Xét tam giác $ABD$ có góc $\\widehat{BDC}$ là góc ngoài tại đỉnh $D$ nên $\\widehat{BDC} = \\widehat{A} + \\widehat{ABD} = x + x = 2x$.\\\\
Vì $BD = BC$ nên tam giác $BDC$ cân tại $B$, suy ra $\\widehat{C} = \\widehat{BDC} = 2x$.\\\\
Mà tam giác $ABC$ cân tại $A$ nên $\\widehat{ABC} = \\widehat{C} = 2x$.\\\\
Tổng ba góc trong tam giác $ABC$ bằng $180^\\circ$ nên: $x + 2x + 2x = 180^\\circ \\Leftrightarrow 5x = 180^\\circ \\Leftrightarrow x = 36^\\circ$.\\\\
Vậy số đo góc $\\widehat{ABC} = 2 \\cdot 36^\\circ = 72^\\circ$.'''
        )
        dapan = '\\shortans[0]{$%s$}\n' % ans
    else:
        bc_len = random.randint(4, 14)
        ans = 108
        noidungcauhoi = (
            '''Cho tam giác $ABC$ cân tại $A$ có góc ở đỉnh $\\widehat{A}$ nhọn và cạnh đáy $BC = %s\\text{ cm}$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = BD = BC$. Tính số đo góc $\\widehat{ADB}$ (đơn vị: độ).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (3.2,0);
\\coordinate (A) at (1.6,4.92);
\\coordinate (D) at (2.21,3.04);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\end{tikzpicture}
\\end{center}'''
            % bc_len
        )

        loigiai = (
            '''Đặt $\\widehat{A} = x$. Vì $AD = BD$ nên tam giác $ABD$ cân tại $D$, suy ra $\\widehat{ABD} = x$ và góc ngoài $\\widehat{BDC} = 2x$.\\\\
Vì $BD = BC$ nên tam giác $BDC$ cân tại $B$, suy ra $\\widehat{C} = \\widehat{BDC} = 2x$, do đó $\\widehat{ABC} = 2x$.\\\\
Trong tam giác $ABC$, ta có: $x + 2x + 2x = 180^\\circ \\Leftrightarrow 5x = 180^\\circ \\Leftrightarrow x = 36^\\circ$.\\\\
Vậy trong tam giác $ABD$, ta có: $\\widehat{ADB} = 180^\\circ - 36^\\circ - 36^\\circ = 108^\\circ$.'''
        )
        dapan = '\\shortans[0]{$%s$}\n' % ans

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
