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

def bt_dang4_p3_b5_c4_hh7(self):
    # Dạng 4: Tính góc trong cấu hình hai tam giác đều chung đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_len = random.randint(4, 10)
        ac_len = random.randint(5, 12)
        if ab_len == ac_len:
            ac_len += 2
        ans = 60

        noidungcauhoi = (
            '''Trên cùng một nửa mặt phẳng bờ chứa đường thẳng $BC$, dựng hai tam giác đều $ABD$ và $ACE$ sao cho điểm $A$ nằm giữa hai điểm $B$ và $C$, biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Gọi $M$ là trung điểm của đoạn thẳng $BE$, $N$ là trung điểm của đoạn thẳng $CD$. Tính số đo góc $\\widehat{MAN}$ (đơn vị: độ).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (A) at (2.4,0);
\\coordinate (C) at (6,0);
\\coordinate (D) at (1.2,2.08);
\\coordinate (E) at (4.2,3.12);
\\coordinate (M) at ($(B)!0.5!(E)$);
\\coordinate (N) at ($(C)!0.5!(D)$);
\\draw[line width=1pt] (B)--(C) (A)--(D)--(B) (A)--(E)--(C) (B)--(E) (C)--(D) (A)--(M) (A)--(N);
\\fill (A) circle (1pt) node[below] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[above] {$D$};
\\fill (E) circle (1pt) node[above] {$E$};
\\fill (M) circle (1pt) node[above left] {$M$};
\\fill (N) circle (1pt) node[above right] {$N$};
\\end{tikzpicture}
\\end{center}'''
            % (ab_len, ac_len)
        )

        loigiai = (
            '''Vì tam giác $ABD$ và tam giác $ACE$ là các tam giác đều nên $AB = AD$, $AE = AC$ và $\\widehat{DAB} = \\widehat{EAC} = 60^\\circ$.\\\\
Vì điểm $A$ nằm giữa $B$ và $C$ nên: $\\widehat{BAE} = 180^\\circ - \\widehat{EAC} = 180^\\circ - 60^\\circ = 120^\\circ$ và $\\widehat{DAC} = 180^\\circ - \\widehat{DAB} = 180^\\circ - 60^\\circ = 120^\\circ$.\\\\
Xét hai tam giác $ABE$ và $ADC$ có: $AB = AD$, $\\widehat{BAE} = \\widehat{DAC} = 120^\\circ$, $AE = AC$.\\\\
Suy ra $\\Delta ABE = \\Delta ADC$ (c.g.c). Do đó $BE = CD$ và $\\widehat{ABE} = \\widehat{ADC}$ (hai cạnh và hai góc tương ứng).\\\\
Vì $M, N$ lần lượt là trung điểm của $BE, CD$ nên $BM = \\dfrac{BE}{2} = \\dfrac{CD}{2} = DN$.\\\\
Xét hai tam giác $ABM$ và $ADN$ có: $AB = AD$, $\\widehat{ABM} = \\widehat{ADN}$, $BM = DN$.\\\\
Suy ra $\\Delta ABM = \\Delta ADN$ (c.g.c), suy ra $\\widehat{BAM} = \\widehat{DAN}$ (hai góc tương ứng).\\\\
Ta có $\\widehat{MAN} = \\widehat{MAD} + \\widehat{DAN} = \\widehat{MAD} + \\widehat{BAM} = \\widehat{BAD} = 60^\\circ$.'''
        )

        dapan = '\\shortans[0]{$%s$}\n' % ans

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
