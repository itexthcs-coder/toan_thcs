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

def bt_dang15_p4_b4_c4_hh7(self):
    # Dạng 15: Đường trung tuyến của tam giác vuông góc với cạnh nối đỉnh hai tam giác vuông cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        am = random.randint(3, 7)
        de = 2 * am

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (-2,-2);\n'
            '\\coordinate (C) at (3,-2);\n'
            '\\coordinate (D) at (-2,2);\n'
            '\\coordinate (E) at (2,3);\n'
            '\\coordinate (M) at (0.5,-2);\n'
            '\\coordinate (K) at (1,-4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(D)--(B) (A)--(E)--(C) (D)--(E);\n'
            '\\draw[line width=1pt, dashed] (K)--(M)--(A) (C)--(K);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\fill (M) circle (1pt) node[below left] {$M$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác nhọn $ABC$. Vẽ ra phía ngoài tam giác này các tam giác vuông cân tại $A$ là $\\Delta ABD$ và $\\Delta ACE$. '
            'Gọi $M$ là trung điểm của $BC$, biết $AM = %s\\text{ cm}$. Trên tia đối của tia $MA$ lấy điểm $K$ sao cho $MK = MA$.\\* '
            'a) Chứng minh $\\Delta ABM = \\Delta KCM$, từ đó suy ra $CK = AB$ và $CK // AB$.\\* '
            'b) Chứng minh $\\Delta DAE = \\Delta ACK$, từ đó tính độ dài $DE$ và chứng minh $AM \\perp DE$.'
            '%s'
            % (am, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ABM$ và $\\Delta KCM$ & $MB = MC$; $\\widehat{AMB} = \\widehat{KMC}$; $MA = MK = %s\\text{ cm}$ & Cạnh -- góc -- cạnh \\\\ \n'
            '\\hline\n'
            '$\\Delta DAE$ và $\\Delta ACK$ & $AD = CA$; $\\widehat{DAE} = \\widehat{ACK}$; $AE = CK$ & Cạnh -- góc -- cạnh \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét $\\Delta ABM$ và $\\Delta KCM$, ta có: $MB = MC$ ($M$ là trung điểm $BC$), $\\widehat{AMB} = \\widehat{KMC}$ (đối đỉnh), $MA = MK = %s\\text{ cm}$.\\* '
            'Vậy $\\Delta ABM = \\Delta KCM$ (c.g.c), suy ra $CK = AB$ và $\\widehat{ABM} = \\widehat{KCM}$.\\* '
            'Vì hai góc $\\widehat{ABM}$ và $\\widehat{KCM}$ ở vị trí so le trong nên $CK // AB$.\n'
            '\\item Vì $CK // AB$ nên $\\widehat{BAC} + \\widehat{ACK} = 180^\\circ$ (hai góc trong cùng phía).\\* '
            'Lại có $\\widehat{DAE} + \\widehat{BAC} + \\widehat{DAB} + \\widehat{EAC} = 360^\\circ$, mà $\\widehat{DAB} = \\widehat{EAC} = 90^\\circ$ nên $\\widehat{DAE} + \\widehat{BAC} = 180^\\circ$.\\* '
            'Suy ra $\\widehat{DAE} = \\widehat{ACK}$.\\* '
            'Xét $\\Delta DAE$ và $\\Delta ACK$ có: $AD = AB = CK$, $\\widehat{DAE} = \\widehat{ACK}$, $AE = AC$.\\* '
            'Vậy $\\Delta DAE = \\Delta ACK$ (c.g.c), suy ra $DE = AK = 2AM = 2 \\cdot %s = %s\\text{ cm}$ và $\\widehat{ADE} = \\widehat{CAK}$.\\* '
            'Gọi $I$ là giao điểm của $MA$ và $DE$. Ta có $\\widehat{DAI} + \\widehat{DAB} + \\widehat{CAK} = 180^\\circ \\Rightarrow \\widehat{DAI} + \\widehat{CAK} = 90^\\circ$.\\* '
            'Thay $\\widehat{CAK} = \\widehat{ADE}$, ta được $\\widehat{DAI} + \\widehat{ADE} = 90^\\circ$, suy ra $\\widehat{AID} = 90^\\circ$, hay $AM \\perp DE$.\n'
            '\\end{enumEX}'
            % (am, am, am, de)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
